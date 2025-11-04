from rest_framework.routers import DefaultRouter
from .views import ConversationViewSet, ConversationParticipantViewSet, MessageViewSet

router = DefaultRouter()
router.register(r'conversations', ConversationViewSet)
router.register(r'participants', ConversationParticipantViewSet)
router.register(r'messages', MessageViewSet)

urlpatterns = router.urls
