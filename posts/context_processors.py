from posts.models import Utilisateur

def utilisateur_connecte(request):
    uid = request.session.get('user_id')
    user = Utilisateur.objects.filter(id=uid).first() if uid else None
    return {'utilisateur_connecte': user}
