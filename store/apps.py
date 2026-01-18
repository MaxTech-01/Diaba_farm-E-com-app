from django.apps import AppConfig


class StoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'store'

    def ready(self):
        # ⚠️ This is the key step: Importing the signals module registers the handlers
        # defined by the @receiver decorator in signals.py.
        import store.signals  # pylint: disable=C0415, W0611
