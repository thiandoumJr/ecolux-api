from datetime import datetime, time

def convert_datetime_to_string():
    datetime_object = datetime.fromtimestamp(time())
    datetime_string = datetime_object.strftime('%Y-%m-%d %H:%M:%S')
    return datetime_string
  
print(convert_datetime_to_string())