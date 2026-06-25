from django.http import HttpResponse

def malibu(request):
    return HttpResponse("Chevrolet Malibu - bu qulaylik va zamonaviy dizaynga ega bo'lgan mashhur biznes-klass avtomobili")

def equinox(request):
    return HttpResponse("Chevrolet Equinox - bu oilaviy sayohatlar va uzoq yo'llar uchun mo'ljallangan keng va qulay krossover")

def tracker(request):
    return HttpResponse("Chevrolet Tracker - bu shahar ichida harakatlanish uchun juda qulay bo'lgan tejamkor va ixcham krossover")

def kia_k5(request):
    return HttpResponse("Kia K5 - bu o'zining o'ziga xos sport dizayni va zamonaviy texnologiyalari bilan ajralib turuvchi sedan")

def hyundai_tucson(request):
    return HttpResponse("Hyundai Tucson - bu zamonaviy ko'rinish va yuqori xavfsizlik tizimlariga ega bo'lgan ommabop yo'ltanlamas")