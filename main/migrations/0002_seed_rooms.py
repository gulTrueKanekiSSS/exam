from django.db import migrations


def create_rooms(apps, schema_editor):
    Room = apps.get_model("main", "Room")
    rooms = [
        {
            "name": "Малый конференц-зал",
            "capacity": 30,
            "description": "Помещение для небольших встреч и презентаций.",
        },
        {
            "name": "Большой конференц-зал",
            "capacity": 120,
            "description": "Зал для крупных мероприятий и конференций.",
        },
        {
            "name": "Переговорная комната",
            "capacity": 12,
            "description": "Комната для деловых переговоров.",
        },
    ]
    for room in rooms:
        Room.objects.get_or_create(name=room["name"], defaults=room)


def delete_rooms(apps, schema_editor):
    Room = apps.get_model("main", "Room")
    Room.objects.filter(
        name__in=[
            "Малый конференц-зал",
            "Большой конференц-зал",
            "Переговорная комната",
        ]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("main", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(create_rooms, delete_rooms),
    ]
