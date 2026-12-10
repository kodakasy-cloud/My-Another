"""Synthetic R03 format probe. Mock DB bytes are NOT SQLCipher."""
import os, uuid, struct as s, hmac, hashlib, time, statistics, json, ctypes as c, ctypes.util, platform
from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes
import cryptography
lib=None if os.name=='nt' else c.CDLL(ctypes.util.find_library('sodium') or 'libsodium.so.23')
if lib is not None:
    assert lib.sodium_init()>=0
    enc=lib.crypto_aead_xchacha20poly1305_ietf_encrypt
    dec=lib.crypto_aead_xchacha20poly1305_ietf_decrypt
    enc.argtypes=[c.c_void_p,c.POINTER(c.c_ulonglong),c.c_char_p,c.c_ulonglong,c.c_char_p,c.c_ulonglong,c.c_void_p,c.c_char_p,c.c_char_p]
    dec.argtypes=[c.c_void_p,c.POINTER(c.c_ulonglong),c.c_void_p,c.c_char_p,c.c_ulonglong,c.c_char_p,c.c_ulonglong,c.c_char_p,c.c_char_p]
def aead(key,nonce,ad,data,decrypt=False):
    if lib is None:
        from nacl.bindings import crypto_aead_xchacha20poly1305_ietf_encrypt, crypto_aead_xchacha20poly1305_ietf_decrypt
        from nacl.exceptions import CryptoError
        try: return crypto_aead_xchacha20poly1305_ietf_decrypt(data,ad,nonce,key) if decrypt else crypto_aead_xchacha20poly1305_ietf_encrypt(data,ad,nonce,key)
        except CryptoError as e: raise ValueError("authentication failed") from e
    out=c.create_string_buffer(len(data)+16); n=c.c_ulonglong()
    rc=dec(out,c.byref(n),None,data,len(data),ad,len(ad),nonce,key) if decrypt else enc(out,c.byref(n),data,len(data),ad,len(ad),None,nonce,key)
    if rc: raise ValueError('authentication failed')
    return out.raw[:n.value]
def label(x): return b'MA/V1/'+x+b'\0'
def hk(k,salt,info): return HKDF(hashes.SHA256(),32,salt,info).derive(k)
def mac(k,m): return hmac.digest(k,m,'sha256')
profiles={1:(65536,3,4),2:(131072,4,4),3:(262144,6,4)}
def arg(p,salt,profile):
    m,t,n=profiles[profile]
    return Argon2id(salt=salt,length=32,iterations=t,lanes=n,memory_cost=m).derive(p)
def uid(): return uuid.uuid4().bytes
def slot(pre,kind,cred,rk,rev,profile):
    salt=os.urandom(16); nonce=os.urandom(24)
    m,t,p=profiles[profile] if kind==1 else (0,0,0)
    x=s.pack('<BBHHHIIIQ',kind,kind,19 if kind==1 else 1,profile,0,m,t,p,rev)+salt+nonce
    key=arg(cred,salt,profile) if kind==1 else hk(cred,salt,label(b'recovery-kek')+pre[16:48])
    return x+aead(key,nonce,label(b'envelope')+pre+x,rk)
def keys(rk,pre,labelname): return hk(rk,pre[16:48],label(labelname))
def header(pre,rev,ps,rs,rk):
    x=pre+s.pack('<Q',rev)+ps+rs
    return x+mac(keys(rk,pre,b'header-mac'),label(b'header')+x)
def parse(h):
    if len(h)!=320 or h[:16]!=b'MA-VLT01'+s.pack('<HHHH',1,1,1,0): raise ValueError('header')
    for i in (16,32):
        if h[i+6]>>4!=4 or h[i+8]>>6!=2: raise ValueError('uuid')
    rev=s.unpack_from('<Q',h,48)[0]; revs=[]
    for kind,off in [(1,56),(2,172)]:
        a,b,v,pr,z,m,t,p,r=s.unpack_from('<BBHHHIIIQ',h,off)
        if (a,b,v,z)!=(kind,kind,19 if kind==1 else 1,0) or not 1<=r<=rev: raise ValueError('slot')
        if kind==1 and profiles.get(pr)!=(m,t,p): raise ValueError('profile')
        if kind==2 and (pr,m,t,p)!=(0,0,0,0): raise ValueError('recovery')
        revs.append(r)
    if rev!=sum(revs)-1: raise ValueError('revision')
def unlock(h,cred,kind):
    parse(h); pre=h[:48]; off=56 if kind==1 else 172; x=h[off:off+116]
    k=arg(cred,x[28:44],s.unpack_from('<H',x,4)[0]) if kind==1 else hk(cred,x[28:44],label(b'recovery-kek')+pre[16:48])
    rk=aead(k,x[44:68],label(b'envelope')+pre+x[:68],x[68:],True)
    if not hmac.compare_digest(h[288:],mac(keys(rk,pre,b'header-mac'),label(b'header')+h[:288])): raise ValueError('mac')
    return rk
def backup(h,db,rk):
    bid=uid(); pre=b'MA-BKP01'+s.pack('<HHI',1,1,0)+bid+h[16:48]+s.pack('<QQIIQB7x',int(time.time()*1000),1,320,1,len(db),1)
    assert len(pre)==104
    k=hk(keys(rk,h[:48],b'backup-base'),bid,label(b'backup-mac')+h[16:48])
    raw=pre+h+db
    return raw+mac(k,label(b'backup')+raw)
def verify(b,cred,kind):
    if len(b)<456 or b[:16]!=b'MA-BKP01'+s.pack('<HHI',1,1,0): raise ValueError('prefix')
    tm,rev,ml,sc,n,reason=s.unpack_from('<QQIIQB',b,64)
    if not (0<=tm<=253402300799999 and 1<=rev<=2**63-1 and ml==320 and sc==1 and 0<n<=2**31 and n%4096==0 and reason in (1,2,3) and b[97:104]==bytes(7) and len(b)==456+n and b[22]>>4==4 and b[24]>>6==2): raise ValueError('bounds')
    h=b[104:424]
    if b[32:64]!=h[16:48]: raise ValueError('ids')
    rk=unlock(h,cred,kind)
    k=hk(keys(rk,h[:48],b'backup-base'),b[16:32],label(b'backup-mac')+h[16:48])
    if not hmac.compare_digest(b[-32:],mac(k,label(b'backup')+b[:-32])): raise ValueError('backup MAC')
    return h,b[424:-32]
def reject(fn):
    try: fn()
    except ValueError: return
    raise AssertionError('unexpected acceptance')
def main():
    result={'environment':platform.platform(),'cryptography':cryptography.__version__,'backend':'cryptography Argon2id/HKDF; libsodium XChaCha; Python HMAC','bench_ms':{},'checks':[]}
    def check(name,fn): fn(); result['checks'].append(name)
    # RFC 5869 test case 1
    check('HKDF RFC5869 TC1',lambda: assert_eq(HKDF(hashes.SHA256(),42,bytes.fromhex('000102030405060708090a0b0c'),bytes.fromhex('f0f1f2f3f4f5f6f7f8f9')).derive(bytes.fromhex('0b'*22)).hex(),'3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf34007208d5b887185865'))
    check('HMAC RFC4231 TC1',lambda: assert_eq(mac(bytes.fromhex('0b'*20),b'Hi There').hex(),'b0344c61d8db38535ca8afceaf0bf12b881dc200c9833da726e9376c2e32cff7'))
    p=b'FICTITIOUS-password-one'; p2=b'FICTITIOUS-password-two'; r=os.urandom(32); rk=os.urandom(32)
    for pr in profiles:
        arg(p,os.urandom(16),pr); times=[]
        for _ in range(5):
            salt=os.urandom(16); start=time.perf_counter(); arg(p,salt,pr); times.append(round((time.perf_counter()-start)*1000,2))
        result['bench_ms'][pr]={'samples':times,'median':statistics.median(times),'min':min(times),'max':max(times)}
    pre=b'MA-VLT01'+s.pack('<HHHH',1,1,1,0)+uid()+uid()
    h=header(pre,1,slot(pre,1,p,rk,1,1),slot(pre,2,r,rk,1,0),rk)
    check('P and R unwrap',lambda: assert_eq((unlock(h,p,1),unlock(h,r,2)),(rk,rk)))
    check('wrong password',lambda: reject(lambda: unlock(h,p2,1)))
    check('unknown profile',lambda: reject(lambda: parse(h[:60]+b'\xff\xff'+h[62:])))
    check('header MAC tamper',lambda: reject(lambda: unlock(h[:-1]+bytes([h[-1]^1]),r,2)))
    h2=header(pre,2,slot(pre,1,p2,rk,2,2),h[172:288],rk)
    check('rewrap preserves R slot and RK',lambda: assert_eq((h2[172:288],unlock(h2,p2,1),unlock(h2,r,2)),(h[172:288],rk,rk)))
    check('old P fails current',lambda: reject(lambda: unlock(h2,p,1)))
    db=os.urandom(4096); b=backup(h,db,rk)
    check('historical backup exact bytes (MOCK DB)',lambda: assert_eq(verify(b,p,1),(h,db)))
    check('new P fails historical',lambda: reject(lambda: verify(b,p2,1)))
    check('backup tamper',lambda: reject(lambda: verify(b[:500]+bytes([b[500]^1])+b[501:],r,2)))
    check('backup trailing byte',lambda: reject(lambda: verify(b+b'X',r,2)))
    print(json.dumps(result,indent=2))
def assert_eq(a,b):
    assert a==b
if __name__=='__main__': main()
