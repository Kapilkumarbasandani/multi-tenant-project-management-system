import React, { useState } from 'react';
import { useQuery, useMutation } from '@apollo/client';
import { GET_PROJECTS, GET_PROJECT_STATISTICS } from '../graphql/queries';
import { DELETE_PROJECT } from '../graphql/mutations';
import ProjectCard from '../components/ProjectCard';
import ProjectForm from '../components/ProjectForm';
import LoadingSpinner from '../components/LoadingSpinner';
import ErrorMessage from '../components/ErrorMessage';
import { Project } from '../types';

const Dashboard: React.FC = () => {
  const organizationSlug = localStorage.getItem('organizationSlug') || 'default-org';
  const [showForm, setShowForm] = useState(false);
  const [editingProject, setEditingProject] = useState<Project | null>(null);
  const [filterStatus, setFilterStatus] = useState<string>('');

  const {
    data: projectsData,
    loading: projectsLoading,
    error: projectsError,
    refetch: refetchProjects,
  } = useQuery(GET_PROJECTS, {
    variables: {
      organizationSlug,
      status: filterStatus || undefined,
    },
  });

  const {
    data: statsData,
    loading: statsLoading,
    refetch: refetchStats,
  } = useQuery(GET_PROJECT_STATISTICS, {
    variables: { organizationSlug },
  });

  const [deleteProject] = useMutation(DELETE_PROJECT);

  const handleCreateProject = () => {
    setEditingProject(null);
    setShowForm(true);
  };

  const handleEditProject = (project: Project) => {
    setEditingProject(project);
    setShowForm(true);
  };

  const handleDeleteProject = async (projectId: string) => {
    if (!window.confirm('Are you sure you want to delete this project?')) {
      return;
    }

    try {
      await deleteProject({
        variables: { id: projectId },
      });
      refetchProjects();
      refetchStats();
    } catch (error) {
      console.error('Error deleting project:', error);
    }
  };

  const handleFormSuccess = () => {
    setShowForm(false);
    setEditingProject(null);
    refetchProjects();
    refetchStats();
  };

  if (projectsError) {
    return (
      <ErrorMessage
        message={projectsError.message}
        onRetry={() => refetchProjects()}
      />
    );
  }

  const projects = projectsData?.projects || [];
  const statistics = statsData?.projectStatistics;

  return (
    <div>
      {/* Header */}
      <div className="mb-8">
        <div className="flex justify-between items-center mb-6">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">Projects Dashboard</h1>
            <p className="text-gray-600 mt-1">
              Manage and track your projects
            </p>
          </div>
          <button onClick={handleCreateProject} className="btn-primary">
            + New Project
          </button>
        </div>

        {/* Statistics */}
        {statsLoading ? (
          <div className="py-8">
            <LoadingSpinner />
          </div>
        ) : statistics ? (
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div className="bg-white rounded-lg shadow p-6">
              <div className="text-3xl font-bold text-primary-600">
                {statistics.totalProjects}
              </div>
              <div className="text-sm text-gray-600 mt-1">Total Projects</div>
            </div>
            <div className="bg-white rounded-lg shadow p-6">
              <div className="text-3xl font-bold text-green-600">
                {statistics.activeProjects}
              </div>
              <div className="text-sm text-gray-600 mt-1">Active Projects</div>
            </div>
            <div className="bg-white rounded-lg shadow p-6">
              <div className="text-3xl font-bold text-blue-600">
                {statistics.totalTasks}
              </div>
              <div className="text-sm text-gray-600 mt-1">Total Tasks</div>
            </div>
            <div className="bg-white rounded-lg shadow p-6">
              <div className="text-3xl font-bold text-purple-600">
                {statistics.overallCompletionRate.toFixed(0)}%
              </div>
              <div className="text-sm text-gray-600 mt-1">Completion Rate</div>
            </div>
          </div>
        ) : null}
      </div>

      {/* Form Modal */}
      {showForm && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
          <div className="bg-white rounded-lg max-w-2xl w-full p-6 max-h-[90vh] overflow-y-auto">
            <h2 className="text-2xl font-bold mb-6">
              {editingProject ? 'Edit Project' : 'Create New Project'}
            </h2>
            <ProjectForm
              project={editingProject || undefined}
              organizationSlug={organizationSlug}
              onSuccess={handleFormSuccess}
              onCancel={() => {
                setShowForm(false);
                setEditingProject(null);
              }}
            />
          </div>
        </div>
      )}

      {/* Filters */}
      <div className="mb-6">
        <div className="flex space-x-2">
          <button
            onClick={() => setFilterStatus('')}
            className={`px-4 py-2 rounded-lg ${
              filterStatus === ''
                ? 'bg-primary-600 text-white'
                : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
            }`}
          >
            All
          </button>
          <button
            onClick={() => setFilterStatus('ACTIVE')}
            className={`px-4 py-2 rounded-lg ${
              filterStatus === 'ACTIVE'
                ? 'bg-primary-600 text-white'
                : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
            }`}
          >
            Active
          </button>
          <button
            onClick={() => setFilterStatus('COMPLETED')}
            className={`px-4 py-2 rounded-lg ${
              filterStatus === 'COMPLETED'
                ? 'bg-primary-600 text-white'
                : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
            }`}
          >
            Completed
          </button>
          <button
            onClick={() => setFilterStatus('ON_HOLD')}
            className={`px-4 py-2 rounded-lg ${
              filterStatus === 'ON_HOLD'
                ? 'bg-primary-600 text-white'
                : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
            }`}
          >
            On Hold
          </button>
        </div>
      </div>

      {/* Projects Grid */}
      {projectsLoading ? (
        <div className="py-12">
          <LoadingSpinner size="lg" />
        </div>
      ) : projects.length === 0 ? (
        <div className="text-center py-12 bg-white rounded-lg shadow">
          <p className="text-gray-600 text-lg">No projects found</p>
          <p className="text-gray-500 mt-2">
            Create your first project to get started
          </p>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {projects.map((project: Project) => (
            <ProjectCard
              key={project.id}
              project={project}
              onEdit={handleEditProject}
              onDelete={handleDeleteProject}
            />
          ))}
        </div>
      )}
    </div>
  );
};

export default Dashboard;
