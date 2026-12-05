import logging
import sys

import httpx
from mcp.server.mcpserver import MCPServer

logging.basicConfig(stream = sys.stderr,
                    level = logging.INFO,
                    format="[trenes-suiza] %(levelname)s %(message)s")

mcp = MCPServer("trenes-suiza")

@mcp.tool()
async def proximos_trenes(origen: str, destino: str, hora: str ) -> str:
    """Busca los próximos trenes entre dos estaciones de Suiza con su hora de salida,
      de llegada, los transbordos y la vía"""
    origen = origen.strip()
    destino = destino.strip()
    if not origen or not destino:
        return ("Error: indica una estación de origen y una de destino,"
        " por ejemplo Küsnacht ZH y Wetzikon ZH")
    if len(hora) != 5 or hora[2] != ":":
        return ("Error: el formato debe de ir con 'HH:MM'")
    logging.info(f"Proximos trenes: {origen}, {destino}, {hora}")
    async with httpx.AsyncClient(timeout=10) as cliente:
        respuesta = await cliente.get("https://transport.opendata.ch/v1/connections",
                                      params={"from": origen, "to": destino, "time": hora, "limit": 3})
    datos = respuesta.json()
    conexiones = datos["connections"]
    if not conexiones:
        return (f"Error: no encuentro trenes de {origen} a {destino} a las {hora}. "
                "Revisa el nombre de las estaciones, por ejemplo Küsnacht ZH o Zürich HB")
    lineas = []
    for conexion in conexiones:
        salida = conexion["from"]["departure"][11:16]
        via = conexion["from"]["platform"]
        llegada = conexion["to"]["arrival"][11:16]
        transbordos = conexion["transfers"]
        lineas.append(f"Sale {salida}, via {via}, llega a las {llegada},  {transbordos} transbordos")

    respuesta_final = "\n".join(lineas)
    return (respuesta_final)
    
if __name__ == "__main__":
    logging.info("arrancando por STDIO")
    mcp.run()
