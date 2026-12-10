# Inventário candidato (não resolvido)
|Componente|Versão direta|Licença upstream indicativa|Gate|
|---|---|---|---|
|rusqlite|0.37.0|MIT|Cargo metadata e licença|
|libsqlite3-sys|transitiva|MIT|versão/features exatas|
|SQLCipher Community|4.x efetivo a medir|BSD-3-Clause|fonte vendored, versão e notice|
|OpenSSL|transitiva vendored|Apache-2.0 se 3.x|versão real, licença, DLLs, provider|
|openssl-sys / openssl-src|transitivas|MIT/Apache-2.0 ou licença declarada por pacote|metadata e fonte|
|argon2|0.5.3|MIT OR Apache-2.0|vetores e build|
|zeroize|1.8.1|MIT OR Apache-2.0|limites e licença|
|cc, pkg-config, vcpkg, hashlink, bitflags, etc.|transitivas possíveis|não concluído|árvore real sem inferência|
|Python cryptography|50.0.0 observado|licenças upstream a conferir|somente experimento|
|libsodium|biblioteca local SONAME 23|ISC|somente experimento|
|PyNaCl|opcional Windows|Apache-2.0 upstream indicativa|somente experimento|
|MSVC/Windows SDK/CRT, Perl|não medidos|termos próprios|redistribuição, runtime, build offline|
Nenhuma conclusão jurídica ou transitiva definitiva. Inventário deve registrar package ID, versão, source, features, license/license_file, notices, hash, componentes C e versão real do codec/provider. Cargo metadata não substitui auditoria de código nativo, CVEs e termos de distribuição. Não misturar licença experimental com licença final do produto.
