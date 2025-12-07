import requests
import smtplib

MY_LAT = -12.282760
MY_LONG = -75.317291


api_key = "9064854120917ec4684c8e4dedbc825a"
request_url = "https://api.openweathermap.org/data/2.5/forecast"

weather_param = {
    "lat":MY_LAT,
    "lon":MY_LONG,
    "appid": api_key,
    "cnt" : 4
}
response = requests.get(url=request_url, params= weather_param)
response.raise_for_status()
weather_data = response.json()

weather_id = weather_data["list"][0]["weather"][0]["id"]


def send_alert():
    connection  = smtplib.SMTP("smtp.gmail.com")
    connection.starttls()
    connection.login(user="karankumarlion.1@gmail.com", password="tqtc dskc jdes ydsb")
    connection.sendmail(from_addr="karankumarlion.1@gmail.com",
                        to_addrs="karankumarlion.1@gmail.com",
                        msg="Subject: Weather Alert \n\n It's gonna rain dude bring and umbrella"
                        )

will_rain = False
for hour_data in weather_data["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if condition_code < 700:
        will_rain = True
if will_rain:
    send_alert()

