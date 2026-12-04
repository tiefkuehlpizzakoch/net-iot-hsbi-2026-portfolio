import asyncio
import aiocoap
import aiocoap.resource as resource

class TempResource(resource.Resource):
    async def render_get(self, request):
        print("Anfrage angekommen von:", request.remote.hostinfo)
        payload = b'{"temp": 21.5}'
        return aiocoap.Message(payload=payload)

async def main():
    root = resource.Site()
    root.add_resource(['temp'], TempResource())

    # Auf allen Interfaces (0.0.0.0) auf UDP-Port 5683 lauschen
    await aiocoap.Context.create_server_context(root, bind=('192.168.14.59', 5683))
    print("CoAP-Server läuft auf Port 5683 (/temp)...")
    await asyncio.get_running_loop().create_future()

if __name__ == "__main__":
    asyncio.run(main())
