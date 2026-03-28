#!/usr/bin/env python3
"""Pure Python PNM (PBM/PGM/PPM) image reader/writer."""
def write_ppm(path,pixels,w,h):
    with open(path,"wb") as f:
        f.write(f"P6\n{w} {h}\n255\n".encode())
        for row in pixels:
            for r,g,b in row: f.write(bytes([r,g,b]))
def read_ppm(path):
    with open(path,"rb") as f:
        magic=f.readline().strip()
        line=f.readline().strip()
        while line.startswith(b"#"): line=f.readline().strip()
        w,h=map(int,line.split()); maxval=int(f.readline().strip())
        data=f.read(); pixels=[]
        i=0
        for y in range(h):
            row=[]
            for x in range(w): row.append((data[i],data[i+1],data[i+2])); i+=3
            pixels.append(row)
    return pixels,w,h
def gradient(w,h):
    return [[(int(x/w*255),int(y/h*255),128) for x in range(w)] for y in range(h)]
if __name__=="__main__":
    import tempfile,os
    tmp=tempfile.mktemp(suffix=".ppm")
    px=gradient(64,48); write_ppm(tmp,px,64,48)
    loaded,w,h=read_ppm(tmp); os.unlink(tmp)
    assert w==64 and h==48; print(f"PPM OK: {w}x{h}")
