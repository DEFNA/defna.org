from __future__ import annotations

from django.http import HttpRequest, HttpResponse
from django.views.decorators.http import require_GET

from config import __version__


@require_GET
def version_txt(request: HttpRequest) -> HttpResponse:
    """Plain-text version at /version.txt, which the workspace's `just check-versions` reads."""
    return HttpResponse(__version__, content_type="text/plain")
