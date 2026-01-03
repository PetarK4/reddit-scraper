import { RedditResult, Status } from '@/types/reddit';
import { ExternalLink, MessageSquare, FileText, Check, X } from 'lucide-react';
import { Checkbox } from '@/components/ui/checkbox';
import { cn } from '@/lib/utils';

interface ResultsTableProps {
  results: RedditResult[];
  onStatusChange: (id: string, status: Status) => void;
}

export function ResultsTable({ results, onStatusChange }: ResultsTableProps) {
  const getScoreClass = (score: number) => {
    if (score >= 80) return 'score-high';
    if (score >= 50) return 'score-medium';
    return 'score-low';
  };

  const handleCheckboxChange = (id: string, currentStatus: Status) => {
    if (currentStatus === 'completed') {
      onStatusChange(id, 'pending');
    } else {
      onStatusChange(id, 'completed');
    }
  };

  const handleSkip = (id: string, e: React.MouseEvent) => {
    e.stopPropagation();
    onStatusChange(id, 'skipped');
  };

  if (results.length === 0) {
    return (
      <div className="flex flex-col items-center justify-center py-20 text-muted-foreground">
        <MessageSquare className="h-12 w-12 mb-4 opacity-50" />
        <p className="text-lg font-medium">No results yet</p>
        <p className="text-sm">Run a search to find engagement opportunities</p>
      </div>
    );
  }

  return (
    <div className="w-full overflow-x-auto">
      <table className="w-full">
        <thead>
          <tr className="border-b border-border text-left">
            <th className="py-3 px-4 text-xs font-semibold uppercase tracking-wider text-muted-foreground w-[35%]">
              Title
            </th>
            <th className="py-3 px-4 text-xs font-semibold uppercase tracking-wider text-muted-foreground w-[100px]">
              Time
            </th>
            <th className="py-3 px-4 text-xs font-semibold uppercase tracking-wider text-muted-foreground w-[140px]">
              Subreddit
            </th>
            <th className="py-3 px-4 text-xs font-semibold uppercase tracking-wider text-muted-foreground w-[80px]">
              Type
            </th>
            <th className="py-3 px-4 text-xs font-semibold uppercase tracking-wider text-muted-foreground w-[80px] text-center">
              Score
            </th>
            <th className="py-3 px-4 text-xs font-semibold uppercase tracking-wider text-muted-foreground w-[100px] text-center">
              Priority
            </th>
            <th className="py-3 px-4 text-xs font-semibold uppercase tracking-wider text-muted-foreground w-[80px] text-center">
              Link
            </th>
            <th className="py-3 px-4 text-xs font-semibold uppercase tracking-wider text-muted-foreground w-[100px] text-center">
              Status
            </th>
          </tr>
        </thead>
        <tbody>
          {results.map((result, index) => (
            <tr 
              key={result.id}
              className={cn(
                "border-b border-border/50 table-row-hover animate-fade-in",
                result.status === 'completed' && "opacity-50",
                result.status === 'skipped' && "opacity-30 line-through"
              )}
              style={{ animationDelay: `${index * 50}ms` }}
            >
              <td className="py-4 px-4">
                <div className="space-y-1">
                  <p className="font-medium text-foreground leading-tight line-clamp-1">
                    {result.title}
                  </p>
                  <p className="text-xs text-muted-foreground line-clamp-2 leading-relaxed">
                    {result.preview}
                  </p>
                </div>
              </td>
              <td className="py-4 px-4">
                <span className="text-sm text-muted-foreground font-mono">
                  {result.timePosted}
                </span>
              </td>
              <td className="py-4 px-4">
                <span className="text-sm text-highlight-blue font-medium">
                  {result.subreddit}
                </span>
              </td>
              <td className="py-4 px-4">
                <div className="flex items-center gap-1.5 text-muted-foreground">
                  {result.type === 'post' ? (
                    <FileText className="h-3.5 w-3.5" />
                  ) : (
                    <MessageSquare className="h-3.5 w-3.5" />
                  )}
                  <span className="text-xs capitalize">{result.type}</span>
                </div>
              </td>
              <td className="py-4 px-4 text-center">
                <span className={cn("score-badge", getScoreClass(result.score))}>
                  {result.score}
                </span>
              </td>
              <td className="py-4 px-4 text-center">
                <span className={cn(
                  "text-sm font-medium",
                  result.priority === 'high' ? 'priority-high' : 'priority-medium'
                )}>
                  {result.priority === 'high' ? '● High' : '○ Medium'}
                </span>
              </td>
              <td className="py-4 px-4 text-center">
                <a
                  href={result.link}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center justify-center p-2 rounded-md hover:bg-muted transition-colors link-external"
                >
                  <ExternalLink className="h-4 w-4" />
                </a>
              </td>
              <td className="py-4 px-4">
                <div className="flex items-center justify-center gap-2">
                  <Checkbox
                    checked={result.status === 'completed'}
                    onCheckedChange={() => handleCheckboxChange(result.id, result.status)}
                    className="border-muted-foreground data-[state=checked]:bg-primary data-[state=checked]:border-primary"
                  />
                  <button
                    onClick={(e) => handleSkip(result.id, e)}
                    className={cn(
                      "p-1 rounded hover:bg-destructive/20 transition-colors",
                      result.status === 'skipped' 
                        ? "text-destructive" 
                        : "text-muted-foreground hover:text-destructive"
                    )}
                    title="Skip this result"
                  >
                    <X className="h-4 w-4" />
                  </button>
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
