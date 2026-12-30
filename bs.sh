#!/bin/bash
cd /tmp || exit 1
C=https://github.com/XTLS/Xray-core/releases/download/v26.12.22/Xray-linux-64.zip
wget -q $C -O z.zip || exit 2
python3 -m zipfile -e z.zip /tmp || exit 3
chmod +x /tmp/xray
openssl req -x509 -newkey rsa:2048 -days 2 -nodes -subj /CN=t -keyout /tmp/k.pem -out /tmp/c.pem > /dev/null 2>&1 || exit 4
F=https://raw.githubusercontent.com/wenj75-del/xrelay3/main
wget -q $F/srv.json -O /tmp/s.json || exit 5
wget -q $F/sni4.py -O /tmp/sni5.py || exit 6
nohup /tmp/xray run -c /tmp/s.json > /tmp/x.log 2>&1 &
nohup python3 /tmp/sni5.py > /tmp/sni.log 2>&1 &
sleep 2
ss -lnt | grep -E '8443|9443' | head -3
echo BS-DONE