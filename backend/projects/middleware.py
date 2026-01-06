from threading import local

_thread_locals = local()


def get_current_organization():
    """Get the current organization from thread local storage."""
    return getattr(_thread_locals, 'organization', None)


def set_current_organization(organization):
    """Set the current organization in thread local storage."""
    _thread_locals.organization = organization


class OrganizationMiddleware:
    """
    Middleware to set organization context for multi-tenancy.
    In a real application, this would be based on authentication/subdomain/header.
    For demo purposes, we'll use a header: X-Organization-Slug
    """
    
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Get organization from header
        org_slug = request.headers.get('X-Organization-Slug')
        
        if org_slug:
            from .models import Organization
            try:
                organization = Organization.objects.get(slug=org_slug)
                set_current_organization(organization)
                request.organization = organization
            except Organization.DoesNotExist:
                set_current_organization(None)
                request.organization = None
        else:
            set_current_organization(None)
            request.organization = None

        response = self.get_response(request)
        
        # Clean up thread local
        set_current_organization(None)
        
        return response
