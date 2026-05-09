import yaml
import json
import datetime

# Load service request
with open('service.yaml') as f:
    data = yaml.safe_load(f)

service = data['service']

# Load device config
with open('devconfig.json') as f:
    device = json.load(f)

src = service['source']
dst = service['destination']

# 1. Check nodes exist
if src not in device['nodes'] or dst not in device['nodes']:
    print("❌ Invalid nodes")
    exit()

# 2. Check if service already exists
for svc in device['services']:
    if svc['source'] == src and svc['destination'] == dst:
        print("❌ Service already exists")
        exit()

# 3. Check ports availability
src_port = "1"
dst_port = "1"

if device['nodes'][src]['ports'][src_port] != "free":
    print("❌ Source port not free")
    exit()

if device['nodes'][dst]['ports'][dst_port] != "free":
    print("❌ Destination port not free")
    exit()

# -------- VALIDATION END -------- #

# -------- PROVISIONING -------- #

device['nodes'][src]['ports'][src_port] = "used"
device['nodes'][dst]['ports'][dst_port] = "used"

new_service = {
    "source": src,
    "destination": dst,
    "bandwidth": service['bandwidth']
}

device['services'].append(new_service)

print("✅ Service Provisioned Successfully")

# Save updated config
with open('devconfig.json', 'w') as f:
    json.dump(device, f, indent=4)
