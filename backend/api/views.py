from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.

def api_home(request, *args, **kwargs):
    # body = request.body  # Raw request body
    # data = {}
    # if body:
    #     import json
    #     data = json.loads(body)  # Parse JSON body

    # data['headers'] = dict(request.headers)  # Get request headers
    # data['method'] = request.method  # Get request method

    return JsonResponse({"message": "Hi there, this is your Django Rest API response"})  # Return JSON response
