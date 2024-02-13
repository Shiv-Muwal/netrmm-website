from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import requests

class EmailValidationView(APIView):
    def get(self, request, *args, **kwargs):
        email = request.query_params.get('email')
        if not email:
            return Response({"error": "Email parameter is required."}, status=status.HTTP_400_BAD_REQUEST)

        # Specify the base URL and API token for the external email validation service
        base_url = 'https://api.validemail.net/'
        token = 'fc1778482d204ad7a11b20818816f905'  # Securely store and use your actual API token

        params = {
            'email': email,
            'token': token
        }

        try:
            response = requests.get(base_url, params=params)
            response.raise_for_status()  # Raises HTTPError for bad responses
            return Response(response.json())
        except requests.exceptions.RequestException as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
