ALL=[]
def m(c,ab,course,unit,fmt,title,why,cap,q,/,late=0,pin=None,**d):
    ALL.append(dict(concept=c,ab=ab,key=c+ab,course=course,unit=unit,fmt=fmt,title=title,why=why,cap=cap,q=q,late=late,pin=pin,d=d))
