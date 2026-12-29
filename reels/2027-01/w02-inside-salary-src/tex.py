import sys; sys.path.insert(0,'/home/claude/worlds'); from tx import *
D='/home/claude/worlds/salary'
def lab(t,c,fs=150,w=1400,h=230,al='right'): return (w,h,f"<div style='width:{w}px;height:{h}px;display:flex;align-items:center;justify-content:{'flex-start' if al=='right' else 'center'};font-size:{fs}px;font-weight:800;color:{c};white-space:nowrap;line-height:1.2'>{t}</div>")
P={'l1':lab('راتب الموظف','#0B3B50'),'l2':lab('الضمان','#ffffff'),'l3':lab('سلفة','#ffffff'),'l4':lab('بيقبض','#ffffff'),'l5':lab('حصة الشركة','#FFDD9A'),
'dW':lab('دينار','#C9D6DC',150,520),'dK':lab('دينار','#0B3B50',150,520),'dA':lab('دينار','#FFDD9A',150,520),'dG':lab('دينار','#E6EEF1',150,520),'pk':lab('للشركة فقط','#BFE9D8',120,1000,200,'center')}
rows=''.join(f"<div style='display:flex;justify-content:space-between;align-items:center;border-top:7px solid #b6c5cc;padding:36px 0'><i style='display:block;height:44px;border-radius:22px;background:#8FB0BD;width:{a}px'></i><i style='display:block;height:44px;border-radius:22px;background:#0B7A55;width:{b}px'></i></div>" for a,b in ((720,260),(560,220),(640,300),(480,240)))
P['slip']=(2160,1520,f"<div style='width:2160px;height:1520px;padding:800px 170px 0'>{rows}</div>")
st=''.join(f"<path d='M{x} -20 L{x-900} 900' stroke='#46E6AE' stroke-opacity='.35' stroke-width='22'/>" for x in range(0,3400,95))
P['lin']=(2400,900,f"<svg width=2400 height=900 style='background:#0F5A52'>{st}</svg>")
# captions
W1,G1,A1='#F4F1E8','#1FD494','#F7B23F'
C=[('شو في جوّا','الراتب؟',G1),('راتب الموظف','<span class=n>600</span> دينار',G1),('أول طبقة','الضمان',G1),('الطبقة الثانية','سلفة',G1),('وبيقبض الموظف','<span class=n>455</span> دينار',G1),('بس في طبقة','ما بيشوفها',A1),('حصة الشركة','بالضمان',A1),('كلفة الراتب عليك','أكثر من <span class=n>685</span>',A1),('شوف الكلفة','كاملة',G1)]
Q={}
for i,(a,b,c) in enumerate(C):
    sh={'#1FD494':'0 4px 0 #0a7d56,0 8px 0 #075c40','#F7B23F':'0 4px 0 #a5690c,0 8px 0 #7a4c06'}[c]
    Q[f'{i}a']=(1080,130,f"<div style='font-size:72px;font-weight:700;color:{W1};text-align:center;line-height:1.2;padding-top:20px;text-shadow:0 3px 16px rgba(0,16,24,.7)'>{a}</div>")
    Q[f'{i}b']=(1080,300,f"<div style='font-size:{150 if len(b)<30 else 138}px;font-weight:900;color:{c};text-align:center;line-height:1.25;white-space:nowrap;text-shadow:{sh},0 20px 34px rgba(0,16,24,.65)'>{b}</div>")
Q['hd']=(1080,140,"<div style='text-align:center;text-shadow:0 2px 10px rgba(0,16,24,.8)'><div style='font-size:28px;font-weight:500;color:#cfd8d6;line-height:1.5'>أرقام للتوضيح</div><div style='font-size:35px;font-weight:700;color:#E6EEF1;direction:ltr;line-height:1.4'>@snbelsystem</div></div>")
make(D,P); make(D+'/cap',Q)
