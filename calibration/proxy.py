"""
The only way out of a solver container.

Solver containers have no network. They get a Unix socket that leads to this
proxy, which runs outside and only connects to the hosts in ALLOWED. Both ends
are in this file:

    proxy.py serve <socket>            outside: HTTP CONNECT proxy
    proxy.py forward <socket> <port>   inside: localhost:<port> -> socket
"""

import asyncio
import os
import sys


ALLOWED = {("api.anthropic.com", 443)}


async def pump(reader, writer):
    try:
        while data := await reader.read(65536):
            writer.write(data)
            await writer.drain()
    except ConnectionError:
        pass
    finally:
        writer.close()


async def connect(reader, writer, upstream):
    up_reader, up_writer = upstream
    await asyncio.gather(pump(reader, up_writer), pump(up_reader, writer))


async def serve(path):
    async def handle(reader, writer):
        request = (await reader.readuntil(b"\r\n\r\n")).decode("latin-1")
        method, target, _ = request.split(" ", 2)
        host, _, port = target.rpartition(":")
        allowed = method == "CONNECT" and (host, int(port)) in ALLOWED
        print("allow" if allowed else "deny", method, target, flush=True)
        if not allowed:
            writer.write(b"HTTP/1.1 403 Forbidden\r\n\r\n")
            await writer.drain()
            writer.close()
            return

        upstream = await asyncio.open_connection(host, int(port))
        writer.write(b"HTTP/1.1 200 Connection established\r\n\r\n")
        await connect(reader, writer, upstream)

    server = await asyncio.start_unix_server(handle, path)
    os.chmod(path, 0o600)
    await server.serve_forever()


async def forward(path, port):
    async def handle(reader, writer):
        await connect(reader, writer, await asyncio.open_unix_connection(path))

    server = await asyncio.start_server(handle, "127.0.0.1", port)
    await server.serve_forever()


if __name__ == "__main__":
    if sys.argv[1] == "serve":
        asyncio.run(serve(sys.argv[2]))
    else:
        asyncio.run(forward(sys.argv[2], int(sys.argv[3])))
