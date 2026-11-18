import os
import uuid

SERVER_RUN_ID = (
    os.environ.get("RAILWAY_DEPLOYMENT_ID")
    or uuid.uuid4().hex
)


class ServerRestartLogoutMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        current_run_id = request.session.get('_server_run_id')

        if current_run_id != SERVER_RUN_ID:
            request.session.flush()
            request.session['_server_run_id'] = SERVER_RUN_ID

        response = self.get_response(request)

        return response