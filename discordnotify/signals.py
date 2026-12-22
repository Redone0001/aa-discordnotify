"""Signals for Discord Notify."""

from django.apps import apps
from django.core.exceptions import ObjectDoesNotExist
from django.db.models.signals import post_save
from django.dispatch import receiver

from allianceauth.notifications.models import Notification
from allianceauth.services.hooks import get_extension_logger

from .app_settings import DISCORDNOTIFY_ENABLED, DISCORDNOTIFY_SUPERUSER_ONLY
from .tasks import task_forward_notification_to_discord

logger = get_extension_logger(__name__)

DISCORD_MULTIVERSE_APP_LABEL = "aadiscordmultiverse"


def _discord_uids_for_user(user) -> list[int]:
    """Return every unique Discord account linked to an Auth user."""
    discord_uids = set()

    try:
        discord_uids.add(user.discord.uid)
    except (AttributeError, ObjectDoesNotExist):
        pass

    if apps.is_installed(DISCORD_MULTIVERSE_APP_LABEL):
        multiverse_user_model = apps.get_model(
            DISCORD_MULTIVERSE_APP_LABEL, "MultiDiscordUser"
        )
        discord_uids.update(
            multiverse_user_model.objects.filter(user=user).values_list(
                "uid", flat=True
            )
        )

    return sorted(discord_uids)


@receiver(post_save, sender=Notification)
def forward_new_notifications(instance, created, raw=False, **kwargs):
    """Forward a new notification received by signal."""
    if raw or not created or not DISCORDNOTIFY_ENABLED:
        return
    if DISCORDNOTIFY_SUPERUSER_ONLY and not instance.user.is_superuser:
        return

    logger.info("Processing notification %d for %s", instance.pk, instance.user)
    discord_uids = _discord_uids_for_user(instance.user)
    if not discord_uids:
        logger.warning("User %s has no linked Discord account", instance.user)
        return

    for discord_uid in discord_uids:
        task_forward_notification_to_discord.delay(
            notification_id=instance.pk,
            discord_uid=discord_uid,
            title=instance.title,
            message=instance.message,
            level=instance.level,
            timestamp=instance.timestamp.isoformat(),
        )
