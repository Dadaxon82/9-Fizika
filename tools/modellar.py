"""Ochiq litsenziyali modellarni js/model/m-*.js ga joylaydi: python3 tools/modellar.py <glb papkasi>. Manbalari – gen/mavzular/t1_1.py MODEL."""
import base64, os, sys
S = sys.argv[1]; D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "js", "model")
for f in sorted(os.listdir(S)):
    n = f[:-4]; b = open(os.path.join(S, f), "rb").read()
    with open(os.path.join(D, f"m-{n}.js"), "w") as h: h.write(f'(window.F9MD=window.F9MD||{{}})["{n}"]="{base64.b64encode(b).decode()}";\n')
    print(n, len(b) // 1024, "KB")
