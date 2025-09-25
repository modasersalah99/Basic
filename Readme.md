#Description
A Python script to simulate IoT devices sending data to EMQX
 
 
#Create Virtual-Environment
python3 -m venv venv
#Activate the VE
source venv/bin/activate
#Install requirements in VE
pip install -r requirements.txt



#Start EMQX 
docker-compose up -d
#Stop Emqx
docker-compose down


#Run the app
1-source venv/bin/activate
2-python app.py
