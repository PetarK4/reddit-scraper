export type PostType = 'post' | 'comment';

export type Priority = 'high' | 'medium';

export type Status = 'pending' | 'completed' | 'skipped';

export interface RedditResult {
  id: string;
  title: string;
  preview: string;
  subreddit: string;
  type: PostType;
  timePosted: string;
  score: number;
  priority: Priority;
  link: string;
  status: Status;
}

export interface FilterOptions {
  timeRange: 'all' | 'day' | 'week' | 'month';
  subreddit: string;
  sortBy: 'score' | 'time' | 'priority';
}
