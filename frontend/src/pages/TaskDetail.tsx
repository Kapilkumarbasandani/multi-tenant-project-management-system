import React, { useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { useQuery, useMutation } from '@apollo/client';
import { GET_TASK, GET_TASK_COMMENTS } from '../graphql/queries';
import { UPDATE_TASK, CREATE_TASK_COMMENT } from '../graphql/mutations';
import LoadingSpinner from '../components/LoadingSpinner';
import ErrorMessage from '../components/ErrorMessage';
import { format } from 'date-fns';
import { TaskStatus, TaskPriority } from '../types';

const TaskDetail: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const [commentContent, setCommentContent] = useState('');
  const [authorEmail, setAuthorEmail] = useState('');

  const {
    data: taskData,
    loading: taskLoading,
    error: taskError,
    refetch: refetchTask,
  } = useQuery(GET_TASK, {
    variables: { id },
  });

  const {
    data: commentsData,
    loading: commentsLoading,
    refetch: refetchComments,
  } = useQuery(GET_TASK_COMMENTS, {
    variables: { taskId: id },
  });

  const [updateTask] = useMutation(UPDATE_TASK);
  const [createComment, { loading: creatingComment }] = useMutation(CREATE_TASK_COMMENT);

  const handleStatusChange = async (newStatus: TaskStatus) => {
    try {
      await updateTask({
        variables: {
          id,
          status: newStatus,
        },
      });
      refetchTask();
    } catch (error) {
      console.error('Error updating task status:', error);
    }
  };

  const handleAddComment = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!commentContent.trim() || !authorEmail.trim()) {
      return;
    }

    try {
      await createComment({
        variables: {
          taskId: id,
          content: commentContent,
          authorEmail,
        },
      });
      setCommentContent('');
      refetchComments();
    } catch (error) {
      console.error('Error creating comment:', error);
    }
  };

  if (taskLoading || commentsLoading) {
    return (
      <div className="py-12">
        <LoadingSpinner size="lg" />
      </div>
    );
  }

  if (taskError) {
    return <ErrorMessage message={taskError.message} />;
  }

  const task = taskData?.task;
  const comments = commentsData?.taskComments || [];

  if (!task) {
    return <ErrorMessage message="Task not found" />;
  }

  return (
    <div>
      {/* Header */}
      <div className="mb-8">
        <Link
          to={`/projects/${task.project.id}`}
          className="text-primary-600 hover:text-primary-700 font-medium mb-4 inline-block"
        >
          ← Back to {task.project.name}
        </Link>

        <div className="bg-white rounded-lg shadow-md p-6">
          <h1 className="text-3xl font-bold text-gray-900 mb-4">{task.title}</h1>

          {/* Status Buttons */}
          <div className="flex space-x-2 mb-6">
            <button
              onClick={() => handleStatusChange('TODO')}
              className={`px-4 py-2 rounded-lg font-medium ${
                task.status === 'TODO'
                  ? 'bg-gray-200 text-gray-800'
                  : 'bg-gray-100 text-gray-600 hover:bg-gray-200'
              }`}
            >
              To Do
            </button>
            <button
              onClick={() => handleStatusChange('IN_PROGRESS')}
              className={`px-4 py-2 rounded-lg font-medium ${
                task.status === 'IN_PROGRESS'
                  ? 'bg-blue-600 text-white'
                  : 'bg-blue-100 text-blue-600 hover:bg-blue-200'
              }`}
            >
              In Progress
            </button>
            <button
              onClick={() => handleStatusChange('DONE')}
              className={`px-4 py-2 rounded-lg font-medium ${
                task.status === 'DONE'
                  ? 'bg-green-600 text-white'
                  : 'bg-green-100 text-green-600 hover:bg-green-200'
              }`}
            >
              Done
            </button>
            <button
              onClick={() => handleStatusChange('BLOCKED')}
              className={`px-4 py-2 rounded-lg font-medium ${
                task.status === 'BLOCKED'
                  ? 'bg-red-600 text-white'
                  : 'bg-red-100 text-red-600 hover:bg-red-200'
              }`}
            >
              Blocked
            </button>
          </div>

          {/* Task Details */}
          <div className="grid grid-cols-2 gap-6 mb-6">
            <div>
              <h3 className="text-sm font-medium text-gray-500 mb-1">Priority</h3>
              <p className="text-lg font-semibold text-gray-900">{task.priority}</p>
            </div>
            <div>
              <h3 className="text-sm font-medium text-gray-500 mb-1">Assignee</h3>
              <p className="text-lg font-semibold text-gray-900">
                {task.assigneeEmail || 'Unassigned'}
              </p>
            </div>
            {task.dueDate && (
              <div>
                <h3 className="text-sm font-medium text-gray-500 mb-1">Due Date</h3>
                <p className="text-lg font-semibold text-gray-900">
                  {format(new Date(task.dueDate), 'MMM dd, yyyy HH:mm')}
                </p>
              </div>
            )}
            <div>
              <h3 className="text-sm font-medium text-gray-500 mb-1">Created</h3>
              <p className="text-lg font-semibold text-gray-900">
                {format(new Date(task.createdAt), 'MMM dd, yyyy')}
              </p>
            </div>
          </div>

          {task.description && (
            <div className="mb-6">
              <h3 className="text-sm font-medium text-gray-500 mb-2">Description</h3>
              <p className="text-gray-700 whitespace-pre-wrap">{task.description}</p>
            </div>
          )}
        </div>
      </div>

      {/* Comments Section */}
      <div className="bg-white rounded-lg shadow-md p-6">
        <h2 className="text-2xl font-bold text-gray-900 mb-6">
          Comments ({comments.length})
        </h2>

        {/* Add Comment Form */}
        <form onSubmit={handleAddComment} className="mb-6">
          <div className="mb-4">
            <label className="label">Your Email</label>
            <input
              type="email"
              value={authorEmail}
              onChange={(e) => setAuthorEmail(e.target.value)}
              className="input-field"
              placeholder="your@email.com"
              required
              disabled={creatingComment}
            />
          </div>
          <div className="mb-4">
            <label className="label">Comment</label>
            <textarea
              value={commentContent}
              onChange={(e) => setCommentContent(e.target.value)}
              className="input-field"
              rows={3}
              placeholder="Add your comment..."
              required
              disabled={creatingComment}
            />
          </div>
          <button
            type="submit"
            className="btn-primary"
            disabled={creatingComment}
          >
            {creatingComment ? 'Adding...' : 'Add Comment'}
          </button>
        </form>

        {/* Comments List */}
        <div className="space-y-4">
          {comments.length === 0 ? (
            <p className="text-center text-gray-500 py-8">
              No comments yet. Be the first to comment!
            </p>
          ) : (
            comments.map((comment: any) => (
              <div
                key={comment.id}
                className="bg-gray-50 rounded-lg p-4 border border-gray-200"
              >
                <div className="flex justify-between items-start mb-2">
                  <span className="font-medium text-gray-900">
                    {comment.authorEmail}
                  </span>
                  <span className="text-sm text-gray-500">
                    {format(new Date(comment.createdAt), 'MMM dd, yyyy HH:mm')}
                  </span>
                </div>
                <p className="text-gray-700 whitespace-pre-wrap">{comment.content}</p>
              </div>
            ))
          )}
        </div>
      </div>
    </div>
  );
};

export default TaskDetail;
