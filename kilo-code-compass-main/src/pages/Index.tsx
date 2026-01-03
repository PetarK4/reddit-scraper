import { useState } from 'react';
import { ExternalLink, X } from 'lucide-react';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Checkbox } from '@/components/ui/checkbox';
import { Tooltip, TooltipContent, TooltipTrigger, TooltipProvider } from '@/components/ui/tooltip';
import { cn } from '@/lib/utils';
import { scrapedResults, subreddits } from '@/data/scrapedResults';

type Status = 'pending' | 'completed' | 'bad';

interface RedditPost {
  id: string;
  title: string;
  type: 'post' | 'comment';
  timeAgo: string;
  exactDate: string;
  subreddit: string;
  link: string;
  score: number;
  status: Status;
}

// Fallback mock data in case scraped data is not available
const mockPosts: RedditPost[] = [
  {
    id: '1',
    title: 'Best AI coding assistants in 2024?',
    type: 'post',
    timeAgo: '2 hours ago',
    exactDate: 'January 3, 2026 at 10:30 AM',
    subreddit: 'r/programming',
    link: 'https://reddit.com/r/programming/example1',
    score: 92,
    status: 'pending',
  },
  {
    id: '2',
    title: 'VS Code extensions for AI code completion',
    type: 'comment',
    timeAgo: '5 hours ago',
    exactDate: 'January 3, 2026 at 7:30 AM',
    subreddit: 'r/vscode',
    link: 'https://reddit.com/r/vscode/example2',
    score: 87,
    status: 'pending',
  },
  {
    id: '3',
    title: 'Copilot vs Tabnine vs Cursor comparison',
    type: 'post',
    timeAgo: '8 hours ago',
    exactDate: 'January 3, 2026 at 4:30 AM',
    subreddit: 'r/webdev',
    link: 'https://reddit.com/r/webdev/example3',
    score: 78,
    status: 'pending',
  },
  {
    id: '4',
    title: 'JetBrains IDE AI plugins worth it?',
    type: 'comment',
    timeAgo: '1 day ago',
    exactDate: 'January 2, 2026 at 2:15 PM',
    subreddit: 'r/IntelliJIDEA',
    link: 'https://reddit.com/r/IntelliJIDEA/example4',
    score: 65,
    status: 'pending',
  },
  {
    id: '5',
    title: 'Looking for Copilot alternative that works offline',
    type: 'post',
    timeAgo: '1 day ago',
    exactDate: 'January 2, 2026 at 9:00 AM',
    subreddit: 'r/learnprogramming',
    link: 'https://reddit.com/r/learnprogramming/example5',
    score: 58,
    status: 'pending',
  },
  {
    id: '6',
    title: 'AI tools for code review automation',
    type: 'comment',
    timeAgo: '2 days ago',
    exactDate: 'January 1, 2026 at 3:45 PM',
    subreddit: 'r/ExperiencedDevs',
    link: 'https://reddit.com/r/ExperiencedDevs/example6',
    score: 52,
    status: 'pending',
  },
  {
    id: '7',
    title: 'Free AI coding assistants for students?',
    type: 'post',
    timeAgo: '3 days ago',
    exactDate: 'December 31, 2025 at 11:20 AM',
    subreddit: 'r/csMajors',
    link: 'https://reddit.com/r/csMajors/example7',
    score: 45,
    status: 'pending',
  },
  {
    id: '8',
    title: 'AI pair programming - is it actually useful?',
    type: 'comment',
    timeAgo: '4 days ago',
    exactDate: 'December 30, 2025 at 6:00 PM',
    subreddit: 'r/programming',
    link: 'https://reddit.com/r/programming/example8',
    score: 41,
    status: 'pending',
  },
  {
    id: '9',
    title: 'What coding AI do you use daily?',
    type: 'post',
    timeAgo: '5 days ago',
    exactDate: 'December 29, 2025 at 8:30 AM',
    subreddit: 'r/webdev',
    link: 'https://reddit.com/r/webdev/example9',
    score: 38,
    status: 'pending',
  },
  {
    id: '10',
    title: 'Switching from Copilot to alternatives - experiences?',
    type: 'comment',
    timeAgo: '1 week ago',
    exactDate: 'December 27, 2025 at 1:15 PM',
    subreddit: 'r/programming',
    link: 'https://reddit.com/r/programming/example10',
    score: 35,
    status: 'pending',
  },
];

// Use scraped data if available, otherwise fall back to mock data
const initialPosts: RedditPost[] = scrapedResults && scrapedResults.length > 0 ? scrapedResults as RedditPost[] : mockPosts;
const availableSubreddits = subreddits && subreddits.length > 0
  ? subreddits
  : ['All', 'r/programming', 'r/vscode', 'r/webdev', 'r/IntelliJIDEA', 'r/learnprogramming', 'r/ExperiencedDevs', 'r/csMajors'];

const Index = () => {
  const [posts, setPosts] = useState<RedditPost[]>(initialPosts);
  const [timeFilter, setTimeFilter] = useState('all');
  const [subredditFilter, setSubredditFilter] = useState('All');

  const handleStatusChange = (id: string, newStatus: Status) => {
    setPosts(prev =>
      prev.map(post =>
        post.id === id ? { ...post, status: newStatus } : post
      )
    );
  };

  const toggleComplete = (id: string, currentStatus: Status) => {
    if (currentStatus === 'completed') {
      handleStatusChange(id, 'pending');
    } else {
      handleStatusChange(id, 'completed');
    }
  };

  const toggleBad = (id: string, currentStatus: Status) => {
    if (currentStatus === 'bad') {
      handleStatusChange(id, 'pending');
    } else {
      handleStatusChange(id, 'bad');
    }
  };

  const matchesTimeFilter = (timeAgo: string): boolean => {
    if (timeFilter === 'all') return true;
    
    const lowerTime = timeAgo.toLowerCase();
    
    if (timeFilter === 'day') {
      return lowerTime.includes('hour') || lowerTime.includes('minute') || lowerTime.includes('second');
    }
    if (timeFilter === 'week') {
      return lowerTime.includes('hour') || lowerTime.includes('minute') || lowerTime.includes('second') ||
             (lowerTime.includes('day') && !lowerTime.includes('week'));
    }
    if (timeFilter === 'month') {
      return !lowerTime.includes('month') && !lowerTime.includes('year');
    }
    return true;
  };

  const filteredPosts = posts
    .filter(post => subredditFilter === 'All' || post.subreddit === subredditFilter)
    .filter(post => matchesTimeFilter(post.timeAgo))
    .sort((a, b) => b.score - a.score);

  // Count only non-bad posts
  const activePostsCount = filteredPosts.filter(post => post.status !== 'bad').length;

  return (
    <TooltipProvider>
      <div className="min-h-screen bg-background px-6 py-4">
        {/* Header Row */}
        <div className="flex items-center justify-between mb-5 pb-3 border-b border-border relative animate-fade-in">
          {/* Left side - Count */}
          <div className="flex items-center gap-4 ml-8">
            <span className="text-lg font-medium group">
              <span className="text-cyan-400 transition-all group-hover:text-cyan-300">found</span>{' '}
              <span className="text-primary font-bold transition-all">
                ({activePostsCount} posts)
              </span>
            </span>
          </div>

          {/* Center - Title */}
          <h1 className="text-xl font-bold tracking-widest absolute left-1/2 -translate-x-1/2 flex items-center gap-2">
            <span className="text-orange-500">REDDIT</span>
            <span className="text-gradient">SCRAPER</span>
          </h1>
          
          <div className="flex items-center gap-3">
            <span className="text-xs text-muted-foreground uppercase tracking-wide">filter</span>
            <Select value={timeFilter} onValueChange={setTimeFilter}>
              <SelectTrigger className="w-28 h-8 text-xs bg-card border-border transition-all hover:border-primary/50">
                <SelectValue placeholder="by time" />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="all">All time</SelectItem>
                <SelectItem value="day">Today</SelectItem>
                <SelectItem value="week">This week</SelectItem>
                <SelectItem value="month">This month</SelectItem>
              </SelectContent>
            </Select>
            <Select value={subredditFilter} onValueChange={setSubredditFilter}>
              <SelectTrigger className="w-40 h-8 text-xs bg-card border-border transition-all hover:border-primary/50">
                <SelectValue placeholder="by subreddit" />
              </SelectTrigger>
              <SelectContent>
                {availableSubreddits.map(sub => (
                  <SelectItem key={sub} value={sub}>{sub}</SelectItem>
                ))}
              </SelectContent>
            </Select>
          </div>
        </div>

        {/* Table */}
        <div className="w-full rounded-lg border border-border bg-card/50 overflow-hidden animate-fade-in-up" style={{ animationDelay: '0.1s' }}>
          {/* Table Header */}
          <div className="grid grid-cols-[2fr_80px_1fr_1fr_100px_100px_100px] gap-4 px-4 py-3 bg-card border-b border-border">
            <div className="text-xs text-muted-foreground font-medium uppercase tracking-wide">
              title of the post or comment
            </div>
            <div className="text-xs text-muted-foreground font-medium uppercase tracking-wide">
              type
            </div>
            <div className="text-xs text-muted-foreground font-medium uppercase tracking-wide">
              how long ago
            </div>
            <div className="text-xs text-muted-foreground font-medium uppercase tracking-wide">
              subreddit
            </div>
            <div className="text-xs text-muted-foreground font-medium uppercase tracking-wide text-center">
              link
            </div>
            <div className="text-xs text-muted-foreground font-medium uppercase tracking-wide text-center">
              score
            </div>
            <div className="text-xs text-muted-foreground font-medium uppercase tracking-wide text-center">
              <div>status</div>
              <div className="text-[10px] opacity-60">✓ done | ✗ bad</div>
            </div>
          </div>

          {/* Table Rows */}
          {filteredPosts.map((post, index) => (
            <div
              key={post.id}
              className={cn(
                "grid grid-cols-[2fr_80px_1fr_1fr_100px_100px_100px] gap-4 px-4 py-4 border-b border-border/50 transition-all duration-300",
                "hover:bg-primary/5 hover:border-l-2 hover:border-l-primary hover:translate-x-1",
                post.status === 'completed' && "bg-emerald-500/10 opacity-60",
                post.status === 'bad' && "bg-destructive/10 opacity-40"
              )}
            >
              <div className={cn(
                "text-sm text-foreground truncate pr-2 transition-colors",
                post.status === 'bad' && "line-through"
              )}>
                {post.title}
              </div>
              <div className="flex items-center">
                <span className={cn(
                  "text-xs font-medium px-2 py-0.5 rounded",
                  post.type === 'post' ? "text-blue-400 bg-blue-500/20" : "text-orange-400 bg-orange-500/20"
                )}>
                  {post.type}
                </span>
              </div>
              <Tooltip>
                <TooltipTrigger asChild>
                  <div className="text-sm text-muted-foreground font-mono cursor-default hover:text-foreground transition-colors">
                    {post.timeAgo}
                  </div>
                </TooltipTrigger>
                <TooltipContent side="top" className="bg-card border-border">
                  <p className="text-sm font-medium">{post.exactDate}</p>
                </TooltipContent>
              </Tooltip>
              <a 
                href={`https://reddit.com/${post.subreddit}`}
                target="_blank"
                rel="noopener noreferrer"
                className="text-sm text-accent font-medium hover:text-accent/80 hover:underline transition-colors cursor-pointer"
              >
                {post.subreddit}
              </a>
              <div className="flex items-center justify-center">
                <a
                  href={post.link}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="text-primary hover:text-primary/80 flex items-center gap-1 text-sm transition-all hover:scale-105"
                >
                  <ExternalLink className="h-4 w-4" />
                  <span className="text-xs">open</span>
                </a>
              </div>
              <div className="flex items-center justify-center">
                <span className={cn(
                  "font-mono font-bold text-sm px-2 py-0.5 rounded transition-all",
                  post.score >= 80 && "text-emerald-400 bg-emerald-500/20",
                  post.score >= 50 && post.score < 80 && "text-yellow-400 bg-yellow-500/20",
                  post.score < 50 && "text-red-400 bg-red-500/20"
                )}>
                  {post.score}
                </span>
              </div>
              <div className="flex items-center justify-center gap-3">
                <Checkbox
                  checked={post.status === 'completed'}
                  onCheckedChange={() => toggleComplete(post.id, post.status)}
                  className="border-muted-foreground data-[state=checked]:bg-emerald-500 data-[state=checked]:border-emerald-500 transition-all hover:scale-110"
                />
                <button
                  onClick={() => toggleBad(post.id, post.status)}
                  className={cn(
                    "w-5 h-5 flex items-center justify-center rounded border transition-all duration-200 hover:scale-110",
                    post.status === 'bad'
                      ? "bg-destructive border-destructive text-destructive-foreground"
                      : "border-muted-foreground text-muted-foreground hover:border-destructive hover:text-destructive"
                  )}
                >
                  <X className="h-3 w-3" />
                </button>
              </div>
            </div>
          ))}
        </div>

        {/* Footer hint */}
        <div className="mt-4 text-center text-xs text-muted-foreground animate-fade-in" style={{ animationDelay: '0.5s' }}>
          Posts with the <span className="text-primary">highest score</span> appear at the top • Hover over time to see exact date • Click links to open in Reddit
        </div>
      </div>
    </TooltipProvider>
  );
};

export default Index;
