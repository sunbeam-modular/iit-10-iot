# using paho-mqtt library
import paho.mqtt.client as mqtt

# define a callback for message 
# - this function will be called automatically 
#           when message will be received 
def on_message(client, userdata, message):
    print("Received msg : ", message.payload)

    # disconnect when 'bye' will be recieved
    if message.payload.decode('utf-8') == 'bye':
        sub_cli.disconnect()

# create a client - subscriber
sub_cli = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

# register on_message callback for client
sub_cli.on_message = on_message

# connect with broker
sub_cli.connect(host='127.0.0.1')

# subscribe for the topic
sub_cli.subscribe(topic='sensor/temp', qos=1)

# keep subscriber running all the time
sub_cli.loop_forever()