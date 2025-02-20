from recherches.models import Utilisateur
from exponent_server_sdk import (
    DeviceNotRegisteredError,
    PushClient,
    PushMessage,
    PushServerError,
    PushTicketError,
)
import os
import requests
from requests.exceptions import ConnectionError, HTTPError



# Optionally providing an access token within a session if you have enabled push security
session = requests.Session()
session.headers.update(
    {
        "Authorization": f"Bearer {os.getenv('EXPO_TOKEN')}",
        "accept": "application/json",
        "accept-encoding": "gzip, deflate",
        "content-type": "application/json",
    }
)

# Basic arguments. You should extend this function with the push features you
# want to use, or simply pass in a `PushMessage` object.
def send_push_message(user, token, message, extra=None):
    try:
        response = PushClient(session=session).publish(
            PushMessage(to=token,
                        body=message,
                        data=extra))
        response.validate_response()
    except PushServerError as exc:
        # Encountered some likely formatting/validation error.
        print(str(exc))
        print("Push Server Error")
    except (ConnectionError, HTTPError) as exc:
        # Encountered some Connection or HTTP error - retry a few times in
        # case it is transient.
        print(str(exc))
        print("Connection or HTTP error")

    except DeviceNotRegisteredError:
        # Mark the push token as inactive
        user.update(expoNotifToken=None)
    except PushTicketError as exc:
        # Encountered some other per-notification error.
        print(str(exc))
        print("Push ticket error")

def send_notifications_to_users_phones ():
    print("Sending notifications to users's phones")
    users = Utilisateur.objects.all()

    for user in users:
        print(user)
        if user.username == "DT9":
            send_push_message(user=user, token=user.expoNotifToken, message="7 nouveaux livres sont disponibles dans Ecolux. Partagez avec nous le dernier exo de livre que vous avez résolu.")
 

def send_notif_to_someone(user, message):
    send_push_message(user=user, token=user.expoNotifToken, message=message)



def run():
    print('okay')
    send_notifications_to_users_phones()