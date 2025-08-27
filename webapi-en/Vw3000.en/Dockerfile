#Use the Python official image as the basic image
FROM python:3.8-slim
 
#Set environment variables
#Define time zone parameters
ENV TZ=Asia/Shanghai
#Set Time Zone
RUN ln -snf /usr/share/zoneinfo/$TZ /etc/localtime && echo '$TZ' > /etc/timezone
 
#Copy the code in the current directory to the /app directory in the container
COPY Vw3000  ./app 

#The working directory is set to /app
WORKDIR /app
 
#Exposed port
EXPOSE 61005/udp
EXPOSE 61005
EXPOSE 61080
EXPOSE 61081
EXPOSE 61085
EXPOSE 1883


#Running applications
ENTRYPOINT  ["python","Vw3dock.py"]
