
# using paho-mqtt library
import paho.mqtt.client as mqtt

# create a client - publisher
pub_cli = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

# connect with broker
pub_cli.connect(host='127.0.0.1')

# creates a thread in background which 
# ensures constitent network connection
# manages network traffic
# frees the main thread to do other work
pub_cli.loop_start()

# publish message on a topic
payload = input("Enter temp to be published : ")
msg_info =  pub_cli.publish(topic='sensor/temp', payload=payload, qos=1)
msg_info.wait_for_publish()
print("Published msg : ", payload)

# to terminate the background thread
pub_cli.loop_stop()

# disconnect from the broker
pub_cli.disconnect()
