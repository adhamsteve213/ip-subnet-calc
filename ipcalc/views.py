from django.shortcuts import render
from django.views import View
from django.http import JsonResponse
from .forms import IPCalculatorForm
from .utils import IPCalculatorUtility
import json


class IPCalculatorView(View):
    """View for IP calculator"""
    template_name = 'ipcalc/calculator.html'

    def get(self, request):
        form = IPCalculatorForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = IPCalculatorForm(request.POST)
        result = None
        error = None

        if form.is_valid():
            try:
                ip_address = form.cleaned_data['ip_address'].strip()
                subnet_mask = form.cleaned_data['subnet_mask'].strip()

                # Validate inputs
                if not IPCalculatorUtility.validate_ip_address(ip_address):
                    error = "Invalid IP address format"
                elif '/' not in subnet_mask and not IPCalculatorUtility.validate_subnet_mask(subnet_mask):
                    error = "Invalid subnet mask format"
                else:
                    result = IPCalculatorUtility.calculate_network_info(ip_address, subnet_mask)

            except ValueError as e:
                error = str(e)

        return render(request, self.template_name, {
            'form': form,
            'result': result,
            'error': error
        })


class SubnettingView(View):
    """View for subnetting calculator"""
    template_name = 'ipcalc/subnetting.html'

    def get(self, request):
        return render(request, self.template_name, {})

    def post(self, request):
        try:
            data = json.loads(request.body)
            network = data.get('network', '')
            num_subnets = data.get('num_subnets', '')

            if not network or not num_subnets:
                return JsonResponse({'error': 'Network and number of subnets are required'}, status=400)

            subnets = IPCalculatorUtility.subnetting(network, num_subnets)
            return JsonResponse({'subnets': subnets})

        except ValueError as e:
            return JsonResponse({'error': str(e)}, status=400)
        except Exception as e:
            return JsonResponse({'error': f'Error: {str(e)}'}, status=400)


class IPToolsAPIView(View):
    """API endpoints for IP tools"""

    def post(self, request):
        try:
            data = json.loads(request.body)
            action = data.get('action')

            if action == 'ip_to_binary':
                ip = data.get('ip')
                if not ip:
                    return JsonResponse({'error': 'IP address required'}, status=400)
                binary = IPCalculatorUtility.ip_to_binary(ip)
                return JsonResponse({'binary': binary})

            elif action == 'subnet_to_cidr':
                mask = data.get('mask')
                if not mask:
                    return JsonResponse({'error': 'Subnet mask required'}, status=400)
                cidr = IPCalculatorUtility.subnet_mask_to_cidr(mask)
                return JsonResponse({'cidr': cidr})

            elif action == 'cidr_to_subnet':
                cidr = data.get('cidr')
                if cidr is None:
                    return JsonResponse({'error': 'CIDR required'}, status=400)
                mask = IPCalculatorUtility.cidr_to_subnet_mask(cidr)
                return JsonResponse({'mask': mask})

            else:
                return JsonResponse({'error': 'Unknown action'}, status=400)

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
