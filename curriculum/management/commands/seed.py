from django.core.management.base import BaseCommand
from curriculum.factory import *

class Command(BaseCommand):
    help = "Seed database with mock university data"

    def handle(self, *args, **options):
       self.stdout.write("begin make data ....")

       UserFactory.create_batch(4)
       StudentFactory.create_batch(2)
       TeacherFactory.create_batch(2)
       SubjectFactory.create_batch(2)
       LecturesFactory.create_batch(2)
       TasksFactory.create_batch(2)

       self.stdout.write("compelete data on university")



