import cv2,re
src=open('asm.py').read().split("if __name__=='__main__':")[0]; exec(src)
_o=over; hide=[1]
def over(im,l,*a,**k):
    return None
im=frame(30); over=_o; TB=fogtab(900,700.,1.3,.9); fog(im,TB,(30,20,4),1)
over(im,C['0a'],0,282,1.,1.12); over(im,C['0b'],0,392,1.,1.08); over(im,C['hd'],0,1752); cv2.imwrite('cov.jpg',im,[1,92]); print(im.shape)
