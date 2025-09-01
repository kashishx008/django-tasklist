from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Task
from .serializers import TaskSerializer

# Create your views here.
# @api_view(['GET']) #this method can only accept 'GET'
# def index(request):
#     courses={ #JSON
#         'name':'Python',
#         'modules': ['flask','Django','RestAPI'],
#         'instructor':'abc'
#     }
#     return Response(courses) #on index method pass this json 




# Handles retrieving all tasks (GET) and creating a new task (POST)
@api_view(['GET', 'POST'])
def task_list(request): #view to get/post all taks
    # Handle GET: List all tasks
    if request.method == 'GET':
        tasks = Task.objects.all()  # Query all Task objects from the database
        serializer = TaskSerializer(tasks, many=True)  # Serialize data for multiple objects
        return Response(serializer.data)  # Return serialized list as JSON

    # Handle POST: Create a new task
    elif request.method == 'POST':
        serializer = TaskSerializer(data=request.data)  # Deserialize and validate incoming JSON data
        if serializer.is_valid():  # If all fields are valid
            serializer.save()  # Save new Task instance to database
            return Response(serializer.data, status=status.HTTP_201_CREATED)  # Respond with created object and HTTP 201
        # If data is invalid, send back errors and HTTP 400
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    


# Handles retrieving (GET), updating (PUT), and deleting (DELETE) a single task by primary key (id)
@api_view(['GET', 'PUT', 'DELETE']) #for for a particular task
def task_detail(request, pk):
    # Try fetching the specific task by ID; return 404 if not found
    try:
        task = Task.objects.get(pk=pk)
    except Task.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    # Handle GET: Retrieve a single task
    if request.method == 'GET':
        serializer = TaskSerializer(task)  # Serialize single Task object
        return Response(serializer.data)  # Return task data as JSON

    # Handle PUT: Update a task by replacing all its data
    elif request.method == 'PUT':
        serializer = TaskSerializer(task, data=request.data)  # Deserialize and validate input for existing Task
        if serializer.is_valid():
            serializer.save()  # Save changes to database
            return Response(serializer.data)  # Return updated task
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)  # Return validation errors if invalid

    # Handle DELETE: Remove the task from the database
    elif request.method == 'DELETE':
        task.delete()  # Delete the task
        return Response(status=status.HTTP_204_NO_CONTENT)  # Respond with HTTP 204 (no content)


