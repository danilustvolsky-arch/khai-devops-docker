# Самопідписаний сертифікат для site1.local; openssl запускається в контейнері alpine
New-Item -ItemType Directory -Force ssl | Out-Null
docker run --rm -v "${PWD}/ssl:/out" alpine:3.20 sh -c "apk add -q openssl && openssl req -x509 -nodes -newkey rsa:2048 -days 365 -subj /CN=site1.local -addext subjectAltName=DNS:site1.local -keyout /out/site1.key -out /out/site1.crt && chmod 644 /out/site1.*"
