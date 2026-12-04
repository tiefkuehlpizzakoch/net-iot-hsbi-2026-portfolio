import asyncio
import json
import aiocoap.resource as resource
import aiocoap

state = {"power": "on", "target": 4.0}
temp = -1.0

class WarehouseTempResource(resource.Resource):
    """find at /warehouse/temp, returns MQTT same format as JSON"""

    async def render_get(self, request):
        payload = json.dumps({"temp": round(temp, 2)}).encode("utf-8")
        return aiocoap.Message(payload=payload, content_format=50)

async def main():
    root = resource.Site()
    root.add_resource(['warehouse', 'temp'], WarehouseTempResource())

    await aiocoap.Context.create_server_context(root, bind=('0.0.0.0', 5683))
    print("CoAP server listening on coap://0.0.0.0:5683/warehouse/temp")
    await asyncio.get_running_loop().create_future()

if __name__ == "__main__":
    asyncio.run(main())