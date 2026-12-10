// Disposable synthetic probe, not product code.
use rusqlite::{Connection, OpenFlags};
use argon2::{Argon2, Algorithm, Version, Params};
use std::{fs, path::Path, time::Instant};
use zeroize::Zeroize;
const MARK: &str = "MA_SYNTHETIC_PRIVATE_MARKER_005B_74A9";
fn key(c: &Connection, hex: &str) {
    assert_eq!(hex.len(),64);
    c.execute_batch(&format!("PRAGMA key = \"x'{}'\"; PRAGMA cipher_compatibility=4;",hex)).unwrap();
}
fn verify(c: &Connection) {
    let v: String=c.query_row("PRAGMA cipher_version",[],|r|r.get(0)).expect("SQLCipher absent");
    assert!(v.starts_with("4."));
    let i:String=c.query_row("PRAGMA integrity_check",[],|r|r.get(0)).unwrap();
    assert_eq!(i,"ok");
    let mut stmt=c.prepare("PRAGMA cipher_integrity_check").unwrap();
    assert!(stmt.query([]).unwrap().next().unwrap().is_none());
    let mut stmt=c.prepare("PRAGMA foreign_key_check").unwrap();
    assert!(stmt.query([]).unwrap().next().unwrap().is_none());
    eprintln!("cipher_version={v}; integrity=ok");
}
fn scan(path:&Path) {
    if let Ok(b)=fs::read(path) {
        assert!(!b.windows(MARK.len()).any(|w|w==MARK.as_bytes()),"synthetic marker found");
        assert!(!b.starts_with(b"SQLite format 3\0"));
        println!("scan encrypted candidate: {} bytes",b.len());
    }
}
fn main() {
    let root=std::env::args().nth(1).expect("fresh directory required");
    let root=Path::new(&root); fs::create_dir(root).expect("must not exist");
    let p=root.join("vault.db");
    let hex="11".repeat(32); // public synthetic key only
    let c=Connection::open(&p).unwrap();
    key(&c,&hex);
    let ver:String=c.query_row("PRAGMA cipher_version",[],|r|r.get(0)).expect("SQLCipher required");
    assert!(ver.starts_with("4."));
    c.execute_batch("PRAGMA journal_mode=DELETE; PRAGMA synchronous=FULL; PRAGMA temp_store=MEMORY; PRAGMA foreign_keys=ON; CREATE TABLE probe (payload TEXT NOT NULL);").unwrap();
    for pragma in ["cipher_page_size","cipher_use_hmac","cipher_hmac_algorithm","cipher_plaintext_header_size","journal_mode","synchronous","temp_store","cipher_provider","cipher_provider_version"] {
        let value:String=c.query_row(&format!("PRAGMA {pragma}"),[],|r| { let v=r.get_ref(0)?; Ok(match v {rusqlite::types::ValueRef::Integer(i)=>i.to_string(),rusqlite::types::ValueRef::Text(t)=>String::from_utf8_lossy(t).into_owned(),_=>"unexpected".into()}) }).unwrap();
        println!("{pragma}={value}");
    }
    c.execute("INSERT INTO probe VALUES (?1)",[MARK]).unwrap();
    verify(&c);
    c.execute_batch("BEGIN IMMEDIATE;").unwrap();
    c.execute("UPDATE probe SET payload=?1",[MARK.repeat(1000)]).unwrap();
    let journal=root.join("vault.db-journal"); assert!(journal.exists()); scan(&journal); scan(&p);
    c.execute_batch("ROLLBACK;").unwrap();
    drop(c); scan(&p);
    let ro=Connection::open_with_flags(&p,OpenFlags::SQLITE_OPEN_READ_ONLY).unwrap(); key(&ro,&hex); verify(&ro);
    assert_eq!(ro.query_row("SELECT payload FROM probe",[],|r|r.get::<_,String>(0)).unwrap(),MARK); drop(ro);
    for wrong in [None,Some("22".repeat(32))] {
        let ro=Connection::open_with_flags(&p,OpenFlags::SQLITE_OPEN_READ_ONLY).unwrap();
        if let Some(h)=wrong {key(&ro,&h);}
        assert!(ro.query_row("SELECT payload FROM probe",[],|r|r.get::<_,String>(0)).is_err());
    }
    println!("SQLCipher positive/negative and journal smoke checks passed");
    for (m,t) in [(65536,3),(131072,4),(262144,6)] {
        let a=Argon2::new(Algorithm::Argon2id,Version::V0x13,Params::new(m,t,4,Some(32)).unwrap());
        for i in 0..6 { let mut out=[0;32]; let now=Instant::now(); a.hash_password_into(b"synthetic-passphrase", &[i+1;16],&mut out).unwrap(); let ms=now.elapsed().as_secs_f64()*1000.; out.zeroize(); if i>0 {println!("argon2,{m},{t},4,{ms:.3}");} }
    }
}
