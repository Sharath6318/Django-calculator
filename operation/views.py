from django.shortcuts import render

from django.views.generic import View
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from json import loads

@method_decorator(csrf_exempt, name='dispatch')
class AdditionView(View):

    def post(self, request, *args, **kwargs):

        data = loads(request.body)

        n1 = data.get("num1")
        n2 = data.get("num2")

        res = n1 + n2

        return JsonResponse({"addition val" : res})


@method_decorator(csrf_exempt, name='dispatch')
class MultiplyView(View):

    def post(self, request, *args, **kwargs):

        data = loads(request.body)

        n1 = data.get("num1")
        n2 = data.get("num2")

        res = n1 * n2

        return JsonResponse({"Multiply val" : res})
    

@method_decorator(csrf_exempt, name='dispatch')
class SubtractionView(View):

    def post(self, request, *args, **kwargs):
        
        data = loads(request.body)

        n1 = data.get("num1")
        n2 = data.get("num2")

        res = n1 - n2

        return JsonResponse({"Suptraction val" : res})

@method_decorator(csrf_exempt, name='dispatch')
class DivisionView(View):

    def post(self, request, *args, **kwargs):

        data = loads(request.body)

        n1 = data.get('num1')
        n2 = data.get('num2')

        res = n1 / n2

        return JsonResponse({'Multiply val' : res})
    
@method_decorator(csrf_exempt, name="dispatch")
class CubeView(View):

    def post(self, request, *args, **kwargs):

        data = loads(request.body)

        n = data.get('num')
        c = data.get('cube')

        res = n ** 3

        return JsonResponse({"Cube :" : res})
    
@method_decorator(csrf_exempt, name = "dispatch")
class FactorialView(View):

    def post(self, request, *args, **kwargs):

        data = loads(request.body)

        n = data.get("num")

        fact = 1

        for i in range(1, n + 1):

            fact *= i

        return JsonResponse({"factorial" : fact})


    
