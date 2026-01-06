import React, { useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { useQuery, useMutation } from '@apollo/client';
import { GET_PROJECT, GET_TASKS } from '../graphql/queries';
import { DELETE_TASK } from '../graphql/mutations';
import TaskCard from '../components/TaskCard';
import TaskForm from '../components/TaskForm';
import LoadingSpinner from '../components/LoadingSpinner';
import ErrorMessage from '../components/ErrorMessage';
import { Task } from '../types';

const ProjectDetail: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const [showTaskForm, setShowTaskForm] = useState(false);
  const [editingTask, setEditingTask] = useState<Task | null>(null);

  const {
    data: projectData,
    loading: projectLoading,
    error: projectError,
  } = useQuery(GET_PROJECT, {
    variables: { id },
  });

  const {
    data: tasksData,
    loading: tasksLoading,
    error: tasksError,
    refetch: refetchTasks,
  } = useQuery(GET_TASKS, {
    variables: { projectId: id },
  });

  const [deleteTask] = useMutation(DELETE_TASK);

  const handleCreateTask = () => {
    setEditingTask(null);
    setShowTaskForm(true);
  };

  const handleEditTask = (task: Task) => {
    setEditingTask(task);
    setShowTaskForm(true);
  };

  const handleDeleteTask = async (taskId: string) => {
    if (!window.confirm('Are you sure you want to delete this task?')) {
      return;
    }

    try {
      await deleteTask({
        variables: { id: taskId },
      });
      refetchTasks();
    } catch (error) {
      console.error('Error deleting task:', error);
    }
  };

  const handleFormSuccess = () => {
    setShowTaskForm(false);
    setEditingTask(null);
    refetchTasks();
  };

  if (projectLoading || tasksLoading) {
    return (
      <div className="py-12">
        <LoadingSpinner size="lg" />
      </div>
    );
  }

  if (projectError || tasksError) {
    return (
      <ErrorMessage
        message={projectError?.message || tasksError?.message || 'An error occurred'}
      />
    );
  }

  const project = projectData?.project;
  const tasks = tasksData?.tasks || [];

  if (!project) {
    return <ErrorMessage message="Project not found" />;
  }

  // Group tasks by status
  const tasksByStatus = {
    TODO: tasks.filter((t: Task) => t.status === 'TODO'),
    IN_PROGRESS: tasks.filter((t: Task) => t.status === 'IN_PROGRESS'),
    DONE: tasks.filter((t: Task) => t.status === 'DONE'),
    BLOCKED: tasks.filter((t: Task) => t.status === 'BLOCKED'),
  };

  return (
    <div>
      {/* Header */}
      <div className="mb-8">
        <Link
          to="/dashboard"
          className="text-primary-600 hover:text-primary-700 font-medium mb-4 inline-block"
        >
          ← Back to Dashboard
        </Link>
        <div className="flex justify-between items-start">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">{project.name}</h1>
            <p className="text-gray-600 mt-2">{project.description}</p>
            <div className="flex items-center space-x-4 mt-4">
              <span className="text-sm text-gray-500">
                {project.taskCount} tasks • {project.completedTaskCount} completed
              </span>
              <span className="text-sm font-medium text-primary-600">
                {project.completionRate.toFixed(0)}% complete
              </span>
            </div>
          </div>
          <button onClick={handleCreateTask} className="btn-primary">
            + New Task
          </button>
        </div>
      </div>

      {/* Task Form Modal */}
      {showTaskForm && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
          <div className="bg-white rounded-lg max-w-2xl w-full p-6 max-h-[90vh] overflow-y-auto">
            <h2 className="text-2xl font-bold mb-6">
              {editingTask ? 'Edit Task' : 'Create New Task'}
            </h2>
            <TaskForm
              task={editingTask || undefined}
              projectId={id!}
              onSuccess={handleFormSuccess}
              onCancel={() => {
                setShowTaskForm(false);
                setEditingTask(null);
              }}
            />
          </div>
        </div>
      )}

      {/* Kanban Board */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {Object.entries(tasksByStatus).map(([status, statusTasks]) => (
          <div key={status} className="bg-gray-100 rounded-lg p-4">
            <h3 className="font-semibold text-gray-900 mb-4">
              {status.replace('_', ' ')} ({statusTasks.length})
            </h3>
            <div className="space-y-3">
              {statusTasks.length === 0 ? (
                <div className="text-center py-8 text-gray-500 text-sm">
                  No tasks
                </div>
              ) : (
                statusTasks.map((task: Task) => (
                  <TaskCard
                    key={task.id}
                    task={task}
                    onEdit={handleEditTask}
                    onDelete={handleDeleteTask}
                  />
                ))
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default ProjectDetail;
