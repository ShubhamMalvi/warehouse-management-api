
from django.urls import path
from .views import PalletListCreateView, PalletUnloadView

urlpatterns = [
    path("", PalletListCreateView.as_view(), name="pallet_list_create"),
    path("<int:pk>/unload/", PalletUnloadView.as_view(), name="pallet_unload"),
]
