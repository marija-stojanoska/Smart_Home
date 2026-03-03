username='mstojan1@depaul.edu'
api_key = 'FD01BC91-4796-DB88-8B44-597C93F2928E'
msg_to = '+17028437426'
msg_from = 'Home Rasp Pi'
#msg_body = 'This is a RaspberryPi test message!!'

import json, subprocess
def send_message(msg_body):
        print("Send message file was triggered")
        request = { "messages" : [ { "source":"rpi", "from":msg_from, "to":msg_to, "body":msg_body } ] }
        request = json.dumps(request)
        cmd = "curl https://rest.clicksend.com/v3/sms/send -u " + username + ":" + api_key + " -H \"Content-Type: application/json\" -X POST --data-raw '" + request + "'"
        print("Success in sending message")
        p = subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,shell=True)
        (output,err) = p.communicate()
        print("this is an output", output)
#print output

