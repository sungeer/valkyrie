from starlette.responses import StreamingResponse

from src.domains.chat import service


async def stream(request):  # noqa
    return StreamingResponse(
        service.stream_chunks(),
        media_type='application/x-ndjson',
        headers={
            'Cache-Control': 'no-cache',
            'X-Accel-Buffering': 'no',
        }
    )
