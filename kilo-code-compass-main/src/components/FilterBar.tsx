import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { FilterOptions } from '@/types/reddit';
import { availableSubreddits } from '@/data/mockResults';

interface FilterBarProps {
  filters: FilterOptions;
  onFilterChange: (filters: FilterOptions) => void;
  resultCount: number;
}

export function FilterBar({ filters, onFilterChange, resultCount }: FilterBarProps) {
  return (
    <div className="flex items-center justify-between gap-4 py-4 border-b border-border">
      <div className="flex items-center gap-2">
        <span className="text-muted-foreground text-sm">Found</span>
        <span className="font-mono text-lg font-semibold text-foreground">{resultCount}</span>
        <span className="text-muted-foreground text-sm">posts</span>
      </div>
      
      <div className="flex items-center gap-3">
        <div className="flex items-center gap-2">
          <span className="text-xs text-muted-foreground uppercase tracking-wide">Time</span>
          <Select
            value={filters.timeRange}
            onValueChange={(value: FilterOptions['timeRange']) => 
              onFilterChange({ ...filters, timeRange: value })
            }
          >
            <SelectTrigger className="w-28 h-8 text-xs bg-secondary border-border">
              <SelectValue />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="all">All time</SelectItem>
              <SelectItem value="day">Past 24h</SelectItem>
              <SelectItem value="week">Past week</SelectItem>
              <SelectItem value="month">Past month</SelectItem>
            </SelectContent>
          </Select>
        </div>

        <div className="flex items-center gap-2">
          <span className="text-xs text-muted-foreground uppercase tracking-wide">Subreddit</span>
          <Select
            value={filters.subreddit}
            onValueChange={(value) => 
              onFilterChange({ ...filters, subreddit: value })
            }
          >
            <SelectTrigger className="w-36 h-8 text-xs bg-secondary border-border">
              <SelectValue />
            </SelectTrigger>
            <SelectContent>
              {availableSubreddits.map((sub) => (
                <SelectItem key={sub} value={sub}>{sub}</SelectItem>
              ))}
            </SelectContent>
          </Select>
        </div>

        <div className="flex items-center gap-2">
          <span className="text-xs text-muted-foreground uppercase tracking-wide">Sort</span>
          <Select
            value={filters.sortBy}
            onValueChange={(value: FilterOptions['sortBy']) => 
              onFilterChange({ ...filters, sortBy: value })
            }
          >
            <SelectTrigger className="w-28 h-8 text-xs bg-secondary border-border">
              <SelectValue />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="score">Score</SelectItem>
              <SelectItem value="time">Recent</SelectItem>
              <SelectItem value="priority">Priority</SelectItem>
            </SelectContent>
          </Select>
        </div>
      </div>
    </div>
  );
}
