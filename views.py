from django.shortcuts import render,redirect,HttpResponse
from home.models import work,done
from django.http import JsonResponse

def home(request):
    if request.method == 'POST':
        wo = request.POST.get('task')
        co = work(todo=wo)
        co.save()
        # if wo:
        #     return JsonResponse({"status": "error", "message": wo})

        

        return JsonResponse({
            "status": "success",
            "id":co.q,
            "todo":co.todo
        })  # <-- JSON response

    # For GET request return HTML
    context = {'obj': work.objects.all()}
    return render(request, 'index.html', context)


def delete(request):
    if(request.method=="POST"):
        m=request.POST.get('hidden')
        work.objects.get(q=m).delete()
        return JsonResponse({"status":"success"})
    return HttpResponse("delete")

def donetask(request):
    if(request.method=="POST"):
         p=request.POST.get("hidden")
         co=done.objects.get(k=p)
         co.delete()
         return JsonResponse({"status":"success"})
    context={
        'obj':done.objects.all()
    }
    return render(request,'done.html',context)
def donee(request):
    if(request.method=="POST"):
        u=request.POST.get('idss')
        work=request.POST.get('main')
        i=request.POST.get('check','off')
        if(i=='off'):
            done.objects.get(k=u).delete()
            return JsonResponse({"status":"success"})
        co=done(k=u,work=work)
        co.save()
        return JsonResponse({"status":"success"})
    return HttpResponse("donee")
# Create your views here.
