from django.contrib import admin
from django.http import Http404
from django.urls import path, include, re_path
from django.conf import settings
from django.views.static import serve


def serve_media(request, path):
    """Serve runtime uploads from MEDIA_ROOT, falling back to bundled media/ on serverless."""
    try:
        return serve(request, path, document_root=settings.MEDIA_ROOT)
    except Http404:
        return serve(request, path, document_root=settings.BASE_DIR / 'media')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('pcm.urls')),
    re_path(r'^media/(?P<path>.*)$', serve_media),
    re_path(r'^static/(?P<path>.*)$', serve, {'document_root': settings.STATIC_ROOT}),
]

handler404 = 'pcm.views.custom_404_view'
handler500 = 'pcm.views.custom_500_view'
