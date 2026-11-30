import cv2, numpy as np, json, urllib.parse as up
PA="7209650288@ybl"; PN="SURAJ KUMAR SHARMA"
PLANS={"STATIC":None,"PRO-M":299,"PRO-Y":2499,"BIZ-M":999,"AD-F":499,"AD-B":999,"AD-FB":1299}
def payload(code,amt):
    q=f"pa={PA}&pn={up.quote(PN)}&mc=0000&mode=02&purpose=00"
    if amt: q+=f"&am={amt}.00&cu=INR&tn=BQ-{code}"
    return "upi://pay?"+q
enc=cv2.QRCodeEncoder.create(); det=cv2.QRCodeDetector()
out={}
for code,amt in PLANS.items():
    p=payload(code,amt)
    m=enc.encode(p)                       # 0/255 modules with border
    mod=(m<128).astype(np.uint8)
    # trim quiet border -> square module grid
    ys,xs=np.where(mod); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    g=mod[y0:y1,x0:x1]
    # find module size
    h,w=g.shape
    # determine module px: first row run length of finder pattern
    run=0
    while g[0,run]==1: run+=1
    ms=run//7; n=h//ms
    grid=g[::ms,::ms][:n,:n] if ms>0 else g
    grid=g[ms//2::ms, ms//2::ms][:n,:n]
    # path
    d="".join(f"M{x} {y}h1v1h-1z" for y in range(n) for x in range(n) if grid[y,x])
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -2 {n+4} {n+4}" shape-rendering="crispEdges"><rect x="-2" y="-2" width="{n+4}" height="{n+4}" fill="#fff"/><path d="{d}" fill="#000"/></svg>'
    # verify by re-rendering and decoding
    big=np.full(((n+8)*8,(n+8)*8),255,np.uint8)
    for y in range(n):
        for x in range(n):
            if grid[y,x]: big[(y+4)*8:(y+5)*8,(x+4)*8:(x+5)*8]=0
    v,_,_=det.detectAndDecode(big)
    print(code,n,len(svg),v==p)
    out[code]={"svg":svg,"upi":p,"amt":amt}
json.dump(out,open("qrs.json","w"))
