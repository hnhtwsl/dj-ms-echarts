from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.conf import settings
import random


@require_GET
def chart_data(request):
    """返回一个简单的 ECharts 数据结构，前端可直接使用。

    如果请求未认证，返回 JSON 错误并使用 401 状态（方便前端接口调用而不是重定向）。
    """
    if not request.user.is_authenticated:
        return JsonResponse({'detail': 'Authentication credentials were not provided.'}, status=401)

    categories = [f'Day {i}' for i in range(1, 8)]
    values = [random.randint(10, 100) for _ in categories]
    data = {
        'title': {'text': '示例折线图'},
        'xAxis': {'type': 'category', 'data': categories},
        'yAxis': {'type': 'value'},
        'series': [{'type': 'line', 'data': values, 'name': '示例'}],
    }
    return JsonResponse(data)


@login_required(login_url='/api/myechart/login/')
def index(request):
    """渲染静态页面，前端将从 `/api/myechart/data/` 拉取图表数据并渲染。"""
    return render(request, 'myechart/index.html')


def logout_view(request):
    """注销当前用户并重定向到登录页（设置在 `LOGIN_URL`）。"""
    logout(request)
    # 强制登出后跳转到 myechart 自定义登录页
    return redirect('/api/myechart/login/')


def login_view(request):
    """简单的登录页面：GET 显示表单，POST 验证并登录后重定向到 next。

    表单字段：username, password, next
    """
    from django.contrib.auth import authenticate, login

    next_url = request.GET.get('next') or request.POST.get('next') or '/api/myechart/'
    print('Login view next_url=', next_url)
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_active:
            login(request, user)
            return redirect(next_url)
        else:
            error = '用户名或密码错误'

    return render(request, 'myechart/login.html', {'next': next_url, 'error': error})
