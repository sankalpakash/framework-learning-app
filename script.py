# Update environment file with provided Supabase credentials
env_file = '''# .env
REACT_APP_SUPABASE_URL=https://figvgahpymnqobanxyfw.supabase.co
REACT_APP_SUPABASE_ANON_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImZpZ3ZnYWhweW1ucW9iYW54eWZ3Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTQ4NDc3MjEsImV4cCI6MjA3MDQyMzcyMX0.vedmzVGlRhXXf4uhy0MDokw1TvS3lB-yCYNKBHXGHiQ
'''

with open('.env', 'w') as f:
    f.write(env_file)

print("✅ Updated .env with your Supabase credentials")