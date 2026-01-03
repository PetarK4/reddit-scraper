import { useState } from 'react';
import { Search, Loader2 } from 'lucide-react';
import { Input } from '@/components/ui/input';
import { Button } from '@/components/ui/button';

interface SearchBarProps {
  onSearch: (query: string) => void;
  isLoading: boolean;
}

export function SearchBar({ onSearch, isLoading }: SearchBarProps) {
  const [query, setQuery] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (query.trim()) {
      onSearch(query.trim());
    }
  };

  return (
    <form onSubmit={handleSubmit} className="flex gap-3 w-full max-w-2xl">
      <div className="relative flex-1">
        <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-muted-foreground" />
        <Input
          type="text"
          placeholder='e.g., "best AI coding tools", "VS Code AI extensions"'
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          className="pl-10 h-11 bg-secondary border-border focus:border-primary focus:ring-primary/20 font-mono text-sm"
        />
      </div>
      <Button 
        type="submit" 
        disabled={isLoading || !query.trim()}
        className="h-11 px-6 bg-primary hover:bg-primary/90 text-primary-foreground font-medium"
      >
        {isLoading ? (
          <>
            <Loader2 className="mr-2 h-4 w-4 animate-spin" />
            Analyzing...
          </>
        ) : (
          'Run Analysis'
        )}
      </Button>
    </form>
  );
}
