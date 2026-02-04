import yaml
import os
from netmiko import ConnectHandler
from datetime import datetime

DRY_RUN=True
OUTPUT_DIR="output"
os.makedirs(OUTPUT_DIR,exist_ok=True)

with open ("inventory.yaml") as f:
    inventory=yaml.safe_load(f)
    devices=inventory["routers"]
with open ("commands.yaml") as f:
    config=yaml.safe_load(f)

for device in devices:
    name=device["name"]
    ip=device["host"]
    output_file=f"output/{name}_logfile.txt"
    conn=None
    if not config:
        print(f"No config for",name,"SKIPPING")
        continue
    try:
        print ("Connecting to", name,ip,".........")
        conn=ConnectHandler(device_type=device["device_type"],
                            host=device["host"],
                            username=device["username"],
                            password=device["password"])
        cmd=config["commands"].get(name,[])
        output=conn.send_command("show ip int brie")
        if "Loopback10" in output:
            status="Config already exist SKIPPING......."
            print (f"{name}Loopback already exist")
        else:    
            if DRY_RUN:
                status=("DRY RUN - no config pushed")
                print (f"DRY RUN for {name}")
                for line in cmd:
                    print (line)
            else:
                conn.send_config_set(cmd)
                status=("Config pushed")
                print (f"config pushed to {name}")
        with open (output_file,"w") as log:
            log.write(f"======{name}=======\n")
            log.write(f"Time : {datetime.now()}\n")
            log.write(f"status : {status}\n\n")
            log.write("config :\n")
            for line in cmd:
                log.write(f"{line}\n\n\n")
    except Exception as e:
        print ('!!!!!!ERROR!!!!! in :',name,e)
    finally:
        if conn:
            conn.disconnect()