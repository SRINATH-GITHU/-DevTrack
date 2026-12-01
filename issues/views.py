import json
import os
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from issues.models import Reporter, Issue, CriticalIssue, LowPriorityIssue

REPORTER_FILE = 'reporter.json'
ISSUES_FILE = 'issues.json'


def load_json(filepath):
    if not os.path.exists(filepath):
        return []
    with open(filepath, 'r',encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)


@csrf_exempt
def reporters_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid Json body'}, status = 400)

        try:
            reporter = Reporter(
                id = data.get('id'),
                name = data.get('name',''),
                email = data.get('email',''),
                team = data.get('team','')
            )
            reporter.validate()
        except ValueError as e:
            return JsonResponse({'error' : str(e)}, status= 400)

        reporters = load_json(REPORTER_FILE)
        record = reporter.to_dict()
        reporters.append(record)
        save_json(REPORTER_FILE, reporters)

        return JsonResponse(record, status = 201)

    if request.method == 'GET':
        reporters = load_json(REPORTER_FILE)
        reporter_id = request.GET.get('id')

        if reporter_id is not None:
            try:
                target_id = int(reporter_id)
            except ValueError:
                return JsonResponse({'error' : 'Invalid reporter Id'}, status = 400)

            for reporter in reporters:
                if reporter['id'] == target_id:
                    return JsonResponse(reporter, status =200)
            return JsonResponse({'error' : 'Reporter not found'}, status = 401)

        return JsonResponse(reporters, safe=False, status = 200)

    return JsonResponse({'error' : 'Method Not Allowed'}, status = 405)


@csrf_exempt
def issues_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({'error' : 'Invalid JSON body'}, status = 400)

        priority = data.get('priority')
  
        issue_kwargs = {
                    'id': data.get('id'),
                    'title': data.get('title', ''),
                    'description': data.get('description', ''),
                    'status': data.get('status', ''),
                    'priority': priority,
                    'reporter_id': data.get('reporter_id'),
                }
        
        if priority == 'critical':
            issue = CriticalIssue(**issue_kwargs)
        elif priority == 'low':
            issue = LowPriorityIssue(**issue_kwargs)
        else:
            issue = issue_kwargs

        try:
            issue.validate()
        except ValueError as e:
            return JsonResponse({'error' : str(e)}, status = 400)

        issues = load_json(ISSUES_FILE)
        record = issue.to_dict()
        issues.append(record)
        save_json(ISSUES_FILE, issues)

        response_data = dict(record)
        response_data['message'] = issue.describe()
        return JsonResponse(response_data, status = 201)

    if request.method == 'GET':
        issues = load_json(ISSUES_FILE)
        issue_id = request.GET.get('id')
        filter_status = request.GET.get('status')

        if issue_id is not None:
            try:
                target_id = int(issue_id)
            except ValueError:
                return JsonResponse({'error' : 'Invalid Issue ID'}, status=400)
            
            for issue in issues:
                if issue['id'] == target_id:
                    return JsonResponse(issue, status = 201)
            return JsonResponse({'error' : 'Issue Not Found'},status= 404)

        if filter_status is not None:
            filtered = [i for i in issues if i.get('status') == filter_status]
            return JsonResponse(filtered, safe=False, status=200)

        return JsonResponse(issues, safe = False, status = 201)

    return JsonResponse({'error': 'Method Not Allowed'}, status = 401)