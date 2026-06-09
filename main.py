from flask import Flask, render_template, Response, redirect, request, session, abort, url_for
import os
from datetime import date
import cv2
import pandas as pd
import numpy as np
from sklearn.cluster import OPTICS
from geopy.distance import geodesic
from sklearn.metrics.pairwise import haversine_distances
import mysql.connector
from math import sin, cos, sqrt, atan2, radians

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  passwd="",
  charset="utf8",
  database="blood_bank"
)

app = Flask(__name__)
app.secret_key = 'abcdef'
UPLOAD_FOLDER = 'static/upload'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/',methods=['POST','GET'])
def index():    
    return render_template('index.html')

@app.route('/login',methods=['POST','GET'])
def login():
    cnt=0
    act=""
    msg=""
    mycursor = mydb.cursor()
    if request.method == 'POST':
        username1 = request.form['uname']
        password1 = request.form['pass']
        mycursor.execute("SELECT count(*) FROM admin where username=%s && password=%s",(username1,password1))
        myresult = mycursor.fetchone()[0]
        if myresult>0:
            session['username'] = username1
            return redirect(url_for('admin')) 
        else:
            msg="Your logged in fail!!!"
            act="wrong"
    return render_template('login.html',msg=msg,act=act)

@app.route('/login_hos',methods=['POST','GET'])
def login_hos():
    cnt=0
    act=""
    msg=""
    if request.method == 'POST':
        username1 = request.form['uname']
        password1 = request.form['pass']
        mycursor = mydb.cursor()
        mycursor.execute("SELECT count(*) FROM bb_register where uname=%s && pass=%s",(username1,password1))
        myresult = mycursor.fetchone()[0]
        if myresult>0:
            session['username'] = username1
            result=" Your Logged in sucessfully**"
            return redirect(url_for('hos_home')) 
        else:
            msg="Invalid Username or Password!"
            act="wrong"
    return render_template('login_hos.html',msg=msg,act=act)

@app.route('/login_donor',methods=['POST','GET'])
def login_donor():
    cnt=0
    act=""
    msg=""
    if request.method == 'POST':
        username1 = request.form['uname']
        password1 = request.form['pass']
        mycursor = mydb.cursor()
        mycursor.execute("SELECT count(*) FROM bb_donor_data where donor_id=%s && pass=%s",(username1,password1))
        myresult = mycursor.fetchone()[0]
        if myresult>0:
            session['username'] = username1
            result=" Your Logged in sucessfully**"
            return redirect(url_for('donor_home')) 
        else:
            msg="Invalid Username or Password!"
            act="wrong"
    return render_template('login_donor.html',msg=msg,act=act)

@app.route('/register', methods=['GET', 'POST'])
def register():
    msg=""
    act=request.args.get("act")
    mycursor = mydb.cursor()
    mycursor.execute("SELECT max(id)+1 FROM bb_register")
    maxid = mycursor.fetchone()[0]
    if maxid is None:
        maxid=1
    
    uid="BBH"+str(maxid)
    if request.method=='POST':
        name=request.form['name']
        location=request.form['location']
        city=request.form['city']
        mobile=request.form['mobile']
        email=request.form['email']
        uname=request.form['uname']
        pass1=request.form['password']
        utype=request.form['utype']
        latitude=request.form['latitude']
        longitude=request.form['longitude']
        now = date.today() #datetime.datetime.now()
        rdate=now.strftime("%d-%m-%Y")
        sql = "INSERT INTO bb_register(id,name,mobile,email,location,city,uname,pass,utype,latitude,longitude) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
        val = (maxid,name,mobile,email,location,city,uname,pass1,utype,latitude,longitude)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcount, "Registered Success")
        msg="success"
            
    return render_template('register.html', msg=msg,uid=uid)

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    msg=""
    act=request.args.get("act")
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM bb_register")
    data = mycursor.fetchall()
    if act=="yes":
        sid=request.args.get("sid")
        mycursor.execute("update bb_register set status=1 where id=%s",(sid,))
        mydb.commit()
        act="success"
    if act=="no":
        sid=request.args.get("sid")
        mycursor.execute("update bb_register set status=2 where id=%s",(sid,))
        mydb.commit()
        act="no"
    return render_template('admin.html',msg=msg,act=act,data=data)

@app.route('/view_donor', methods=['GET', 'POST'])
def view_donor():
    msg=""
    act=request.args.get("act")
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM bb_donor")
    data = mycursor.fetchall()
    return render_template('view_donor.html',msg=msg,act=act,data=data)

@app.route('/hos_home', methods=['GET', 'POST'])
def hos_home():
    msg=""
    uname=""
    if 'username' in session:
        uname = session['username']
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM bb_register where uname=%s",(uname,))
    data = mycursor.fetchone()
    return render_template('hos_home.html',data=data)

@app.route('/add_donor', methods=['GET', 'POST'])
def add_donor():
    msg=""
    uname=""
    mess=""
    email=""
    name=""
    mobile=""
    act=request.args.get("act")
    if 'username' not in session:
        return redirect('/login_hos')
    uname = session['username']
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM bb_register where uname=%s",(uname,))
    data = mycursor.fetchone()
    hospital=data[1]
    lat=data[10]
    lon=data[11]

    ff=open("static/dnr.txt","r")
    dnr=ff.read()
    ff.close()
    dnr1=int(dnr)+1
    dnr_id="DNR"+str(dnr1)
    mycursor.execute("SELECT max(id)+1 FROM bb_donor_data")
    maxid = mycursor.fetchone()[0]
    if maxid is None:
        maxid=1

    if request.method=='POST':
        donor_id=request.form['donor_id']
        name=request.form['name']
        gender=request.form['gender']
        dob=request.form['dob']
        blood_grp=request.form['blood_grp']
        mobile=request.form['mobile']
        email=request.form['email']
        address=request.form['address']
        district=request.form['district']
        pincode=request.form['pincode']
        latitude=request.form['latitude']
        longitude=request.form['longitude']
        pass1="1234"
        
        ff=open("static/dnr.txt","w")
        ff.write(str(dnr1))
        ff.close()
        now = date.today() #datetime.datetime.now()
        rdate=now.strftime("%d-%m-%Y")
        rd=rdate.split("-")
        yr=int(rd[2])

        db1=dob.split('-')
        yr1=int(db1[0])
        age=yr-yr1
        sql = "INSERT INTO bb_donor_data(id,donor_id,name,gender,dob,age,blood_grp,contact,email,address,district,pincode,latitude,longitude,screening_date,last_donation,donate_count,availability,uname,pass,hospital,cert_issued,hname) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
        val = (maxid,donor_id,name,gender,dob,age,blood_grp,mobile,email,address,district,pincode,latitude,longitude,rdate,'','0','','-',pass1,hospital,'No',uname)
        mycursor.execute(sql, val)
        mydb.commit()

        mess="Donor Info: Donor ID: "+donor_id+", Password: "+pass1+" by "+uname+" (Blood Bank)"
        print(mycursor.rowcount, "Registered Success")
        msg="success"
    return render_template('add_donor.html',data=data,act=act,msg=msg,mess=mess,name=name, mobile=mobile, dnr_id=dnr_id,lat=lat,lon=lon)

#OPTICS
def optics_search():
    uname = session['username']
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM bb_register where uname=%s",(uname,))
    data = mycursor.fetchone()
    hos=data[1]
    latx=data[10]
    lonx=data[11]
    hospital_location = (latx, lonx) 
    donors=pd.read_csv("static/dataset/tamil_nadu_donors.csv")

    # Convert lat/lon to numpy array
    coords = donors[['latitude', 'longitude']].to_numpy()

    # OPTICS clustering
    optics_model = OPTICS(min_samples=1, max_eps=0.02, metric='euclidean')  # ~2km max_eps in degree
    optics_model.fit(coords)

    # Assign cluster labels
    donors['cluster'] = optics_model.labels_

    # Compute actual distance to hospital
    donors['distance_km'] = donors.apply(
        lambda row: geodesic(hospital_location, (row['latitude'], row['longitude'])).km, axis=1
    )
    # Filter donors within 2km
    nearby_donors = donors[donors['distance_km'] <= 2]
    coords_rad = np.radians(coords)
    # OPTICS with haversine
    model = OPTICS(min_samples=1, max_eps=2/6371, metric='precomputed')  # 2km radius
    # Compute pairwise Haversine distance matrix
    dists = haversine_distances(coords_rad) * 6371  # in km
    # Fit the model
    model.fit(dists)

@app.route('/hos_donor', methods=['GET', 'POST'])
def hos_donor():
    msg=""
    uname=""
    st=""
    data2=[]
    data4=[]
    data5=[]
    mdata=[]
    city=""
    stf=""
    blood_grp=""
    lat=""
    lon=""
    R = 6373.0
    if 'username' not in session:
        return redirect('/login_hos')
    uname = session['username']
    #uname="BBH2"
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM bb_register where uname=%s",(uname,))
    data = mycursor.fetchone()
    hos=data[1]
    latx=data[10]
    lonx=data[11]
    mycursor.execute("SELECT distinct(city) FROM bb_donor")
    data1 = mycursor.fetchall()
    now = date.today() #datetime.datetime.now()
    rdate=now.strftime("%d-%m-%Y")
    if request.method=='POST':
        stf="1"
        blood_grp=request.form['blood_grp']
        lat=request.form['latitude']
        lon=request.form['longitude']
        t1=request.form['t1']
        lat2=float(lat)
        lon2=float(lon)
        dtg1=[]
        dtg1.append(data[10])
        dtg1.append(data[11])
        dtg1.append(data[1])
        data4.append(dtg1)
        print("#######")
        print(data4)      
        mycursor.execute("SELECT * FROM bb_donor_data where blood_grp=%s",(blood_grp,))
        sdata= mycursor.fetchall()
        dt1=[]
        for d1 in sdata:
            lat1=float(d1[12])
            lon1=float(d1[13])
            from math import radians
            lat1 = radians(lat1)
            lon1 = radians(lon1)
            lat2 = radians(lat2)
            lon2 = radians(lon2)
            dlon = lon2 - lon1
            dlat = lat2 - lat1
            a = sin(dlat / 2)**2 + cos(lat1) * cos(lat2) * sin(dlon / 2)**2
            c = 2 * atan2(sqrt(a), sqrt(1 - a))
            distance = R * c
            print(distance)
            if distance<=15 and distance>0:
                print("##")
                
                print("Donor:"+d1[1])
                print("Result:", distance)
                dis=round(distance,2)
                dis1=str(dis)
                dds=str(distance)
                ddv=dds[0:2]
                dt1.append(d1[1])
                dtg=[]
                dtg.append(d1[12])
                dtg.append(d1[13])
                dtg.append(d1[9])
                dtg.append(d1[10])
                dtg.append(d1[2])
                dtg.append(d1[1])
                data5.append(dtg)
                print("***")
                print(data5)

        if len(dt1)>0:
            st="1"
        for ds1 in dt1:
            print(ds1)
            mycursor.execute("SELECT * FROM bb_donor_data where donor_id=%s",(ds1,))
            sdata1= mycursor.fetchall()
            for dg in sdata1:
                data2.append(dg)
        if t1=="2":
            gid=request.form.getlist('gid[]')
            mess=request.form['mess']
            etime=request.form['etime']
            units = request.form['units']

            mycursor.execute("SELECT max(id)+1 FROM bb_send")
            maxid = mycursor.fetchone()[0]
            if maxid is None:
                maxid=1
            sql = "insert into bb_send(id,uname,message,etime,blood_grp,rdate,status,units) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)"
            val = (maxid,uname,mess,etime,blood_grp,rdate,'0',units)
        
            mycursor.execute(sql, val)
            mydb.commit()
            ##
            i=0
            for g1 in gid:
                mycursor.execute("SELECT max(id)+1 FROM bb_send_donor")
                maxid2 = mycursor.fetchone()[0]
                if maxid2 is None:
                    maxid2=1
                sql = "insert into bb_send_donor(id,sid,uname,donor,blood_grp,status) VALUES (%s,%s,%s,%s,%s,%s)"
                val = (maxid2,maxid,uname,g1,blood_grp,'0')
            
                mycursor.execute(sql, val)
                mydb.commit()

                mycursor.execute("SELECT * FROM bb_donor_data where donor_id=%s",(g1,))
                mdd1= mycursor.fetchall()
                mes="Blood Donation("+blood_grp+") Required, by"+hos
                for md1 in mdd1:
                    if i<3:
                        dm=[]
                        dm.append(md1[2])
                        dm.append(md1[7])
                        dm.append(mes)
                        mdata.append(dm)
                i+=1
            msg="sent"
    return render_template('hos_donor.html',msg=msg,data=data,data1=data1,data2=data2,data4=data4,data5=data5,stf=stf,mdata=mdata,st=st,city=city,blood_grp=blood_grp,lat=lat,lon=lon)

@app.route('/hos_req', methods=['GET', 'POST'])
def hos_req():
    msg=""
    uname=""
    st=""
    data2=[]
    city=""
    blood_grp=""
    if 'username' in session:
        uname = session['username']
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM bb_register where uname=%s",(uname,))
    data = mycursor.fetchone()
    mycursor.execute("SELECT * FROM bb_send where uname=%s order by id desc",(uname,))
    data2 = mycursor.fetchall()
    return render_template('hos_req.html',msg=msg,data=data,data2=data2)

@app.route('/hos_donorst', methods=['GET', 'POST'])
def hos_donorst():
    msg=""
    uname=""
    sid=request.args.get("sid")
    act=request.args.get("act")
    st=""
    data2=[]
    data4=[]
    data5=[]
    data6=[]
    data7=[]
    city=""
    blood_grp=""
    if 'username' in session:
        uname = session['username']
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM bb_register where uname=%s",(uname,))
    data = mycursor.fetchone()

    mycursor.execute("SELECT * FROM bb_send_donor s,bb_donor_data d where s.donor=d.donor_id && s.sid=%s order by s.id desc",(sid,))
    data2 = mycursor.fetchall()

    mycursor.execute("SELECT * FROM bb_send where id=%s",(sid,))
    dat1 = mycursor.fetchone()
    hos=dat1[1]
    mycursor.execute("SELECT * FROM bb_register where uname=%s",(hos,))
    dat2 = mycursor.fetchone()
    latt=dat2[10]
    lonn=dat2[11]
    dtg1=[]
    dtg1.append(dat2[10])
    dtg1.append(dat2[11])
    dtg1.append(dat2[1])
    data4.append(dtg1)
    
    mycursor.execute("SELECT * FROM bb_send_donor s,bb_donor_data d where s.donor=d.donor_id && s.sid=%s order by s.id desc",(sid,))
    data21 = mycursor.fetchall()
    for dd1 in data21:
        dt=[]
        mycursor.execute("SELECT * FROM bb_donor_data where donor_id=%s",(dd1[3],))
        d1 = mycursor.fetchone()
    
        if dd1[5]==1 or dd1[5]==3:
            dtg=[]
            dtg.append(d1[12])
            dtg.append(d1[13])
            dtg.append(d1[9])
            dtg.append(d1[10])
            dtg.append(d1[2])
            dtg.append(d1[1])
            data6.append(dtg)
        elif dd1[5]==2:
            dtg=[]
            dtg.append(d1[12])
            dtg.append(d1[13])
            dtg.append(d1[9])
            dtg.append(d1[10])
            dtg.append(d1[2])
            dtg.append(d1[1])
            data7.append(dtg)
        else:
            dtg=[]
            dtg.append(d1[12])
            dtg.append(d1[13])
            dtg.append(d1[9])
            dtg.append(d1[10])
            dtg.append(d1[2])
            dtg.append(d1[1])
            data5.append(dtg)
    if act=="donate":
        rid=request.args.get("rid")
        now = date.today() #datetime.datetime.now()
        rdate=now.strftime("%d-%m-%Y")
        mycursor.execute("SELECT * FROM bb_send_donor where id=%s",(rid,))
        d1 = mycursor.fetchone()
        mycursor.execute("SELECT * FROM bb_donor_data where donor_id=%s",(d1[3],))
        d2 = mycursor.fetchone()
        
        fn="C"+rid+".jpg"
        image = cv2.imread('static/img/c1.jpg',cv2.IMREAD_UNCHANGED)
        name=d2[2]
        bgrp=d2[9]   
        position = (530,390)
        cv2.putText(image, name, position, cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 0), 1) 
        cv2.imwrite("static/upload/"+fn, image)

        position = (550,435)
        cv2.putText(image, bgrp, position, cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 0), 1) 
        cv2.imwrite("static/upload/"+fn, image)

        position = (720,520)
        cv2.putText(image, rdate, position, cv2.FONT_HERSHEY_COMPLEX, 1, (0, 0, 0), 1) 
        cv2.imwrite("static/upload/"+fn, image)

        mycursor.execute("SELECT count(*) FROM bb_send_donor where donor=%s && status=3",(d1[3],))
        d3 = mycursor.fetchone()[0]
        dcount=d3+1
        mycursor.execute("update bb_donor_data set last_donation=%s,donate_count=%s,cert_issued='Yes' where donor_id=%s",(rdate,dcount,d1[3]))
        mydb.commit()
        mycursor.execute("update bb_send_donor set status=3,rdate=%s where id=%s",(rdate,rid))
        mydb.commit()
        msg="ok"
    return render_template('hos_donorst.html',msg=msg,data=data,data2=data2,sid=sid,data4=data4,data5=data5,data6=data6,data7=data7,latt=latt,lonn=lonn)

@app.route('/donor_home', methods=['GET', 'POST'])
def donor_home():
    msg=""
    uname=""
    act=request.args.get("act")
    if 'username' in session:
        uname = session['username']
        
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM bb_donor_data where donor_id=%s",(uname,))
    data = mycursor.fetchone()

    mycursor.execute("SELECT * FROM bb_send_donor d,bb_send s,bb_register h where d.sid=s.id && s.uname=h.uname && d.donor=%s order by d.id desc",(uname,))
    data2 = mycursor.fetchall()
    print(data2,"data2")

    if act=="yes":
        rid=request.args.get("rid")
        mycursor.execute("update bb_send_donor set status=1 where id=%s",(rid,))
        mydb.commit()
        return redirect(url_for('donor_home'))

    if act=="no":
        rid=request.args.get("rid")
        mycursor.execute("update bb_send_donor set status=2 where id=%s",(rid,))
        mydb.commit()
        return redirect(url_for('donor_home'))
        
    return render_template('donor_home.html',data=data,act=act,data2=data2)

@app.route('/donor_info', methods=['GET', 'POST'])
def donor_info():
    msg=""
    uname=""
    act=request.args.get("act")
    if 'username' in session:
        uname = session['username']
        
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM bb_donor_data where donor_id=%s",(uname,))
    data = mycursor.fetchone()

    mycursor.execute("SELECT b.*, h.name FROM bb_send_donor b join bb_register h on b.uname=h.uname where b.donor=%s order by id desc",(uname,))
    data2 = mycursor.fetchall()
    print(data2)

    return render_template('donor_info.html',data=data,act=act,data2=data2)

@app.route('/logout')
def logout():
    # remove the username from the session if it is there
    session.pop('username', None)
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.secret_key = os.urandom(12)
    app.run(debug=True,host='0.0.0.0', port=5000)
