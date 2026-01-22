import os
import shutil
from pathlib import Path
from typing import Dict, Any, Optional
from agents.base_agent import BaseAgent


class FileAgent(BaseAgent):
    """
    Agent for file and folder operations.
    Handles reading, writing, listing, and basic file management tasks.
    """
    
    def __init__(self):
        super().__init__(
            name="File Agent",
            description="Handles file and folder operations like reading, writing, listing, and management"
        )
        self.allowed_extensions = {'.txt', '.py', '.js', '.html', '.css', '.json', '.md', '.csv'}
        self.max_file_size = 1024 * 1024  # 1MB limit
    
    async def run(self, input_text: str, context: Optional[Dict[str, Any]] = None) -> str:
        """Execute file operations based on user input."""
        try:
            input_lower = input_text.lower()
            
            if any(word in input_lower for word in ['list', 'ls', 'dir']):
                return await self._list_files(input_text)
            elif any(word in input_lower for word in ['read', 'cat', 'view']):
                return await self._read_file(input_text)
            elif any(word in input_lower for word in ['write', 'create', 'save']):
                return await self._write_file(input_text)
            elif any(word in input_lower for word in ['delete', 'remove', 'rm']):
                return await self._delete_file(input_text)
            elif any(word in input_lower for word in ['copy', 'cp']):
                return await self._copy_file(input_text)
            elif any(word in input_lower for word in ['move', 'mv']):
                return await self._move_file(input_text)
            else:
                return "📁 File Agent: I can help with file operations. Try: list files, read <filename>, write <filename>, delete <filename>, copy <source> <dest>, or move <source> <dest>"
                
        except Exception as e:
            return f"❌ File operation failed: {str(e)}"
    
    async def _list_files(self, input_text: str) -> str:
        """List files in current or specified directory."""
        # Extract directory path from input
        parts = input_text.split()
        directory = "."
        
        if len(parts) > 2:
            directory = parts[-1].strip('"\'')
        
        try:
            path = Path(directory)
            if not path.exists():
                return f"❌ Directory '{directory}' does not exist"
            
            if path.is_file():
                return f"📄 {path.name} ({path.stat().st_size} bytes)"
            
            files = []
            for item in path.iterdir():
                if item.is_file():
                    size = item.stat().st_size
                    files.append(f"📄 {item.name} ({size} bytes)")
                else:
                    files.append(f"📁 {item.name}/")
            
            if not files:
                return f"📂 Directory '{directory}' is empty"
            
            return f"📂 Contents of '{directory}':\n" + "\n".join(sorted(files))
            
        except Exception as e:
            return f"❌ Failed to list directory: {str(e)}"
    
    async def _read_file(self, input_text: str) -> str:
        """Read file contents."""
        parts = input_text.split()
        if len(parts) < 2:
            return "❌ Please specify a file to read: 'read <filename>'"
        
        filename = parts[-1].strip('"\'')
        try:
            path = Path(filename)
            if not path.exists():
                return f"❌ File '{filename}' does not exist"
            
            if not path.is_file():
                return f"❌ '{filename}' is not a file"
            
            if path.stat().st_size > self.max_file_size:
                return f"❌ File '{filename}' is too large (>1MB)"
            
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            return f"📄 Contents of '{filename}':\n\n```\n{content}\n```"
            
        except UnicodeDecodeError:
            return f"❌ Cannot read '{filename}' - binary file or unsupported encoding"
        except Exception as e:
            return f"❌ Failed to read file: {str(e)}"
    
    async def _write_file(self, input_text: str) -> str:
        """Write content to file."""
        # This is a simplified version - in practice, you'd want better content extraction
        parts = input_text.split('"')
        if len(parts) < 3:
            return "❌ Please specify filename and content: 'write \"filename\" \"content\"'"
        
        filename = parts[1]
        content = parts[3] if len(parts) > 3 else ""
        
        try:
            path = Path(filename)
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            return f"✅ Successfully wrote to '{filename}'"
            
        except Exception as e:
            return f"❌ Failed to write file: {str(e)}"
    
    async def _delete_file(self, input_text: str) -> str:
        """Delete file or directory."""
        parts = input_text.split()
        if len(parts) < 2:
            return "❌ Please specify a file/directory to delete: 'delete <filename>'"
        
        target = parts[-1].strip('"\'')
        try:
            path = Path(target)
            if not path.exists():
                return f"❌ '{target}' does not exist"
            
            if path.is_file():
                path.unlink()
                return f"✅ Deleted file '{target}'"
            elif path.is_dir():
                shutil.rmtree(path)
                return f"✅ Deleted directory '{target}'"
            else:
                return f"❌ '{target}' is neither a file nor directory"
                
        except Exception as e:
            return f"❌ Failed to delete: {str(e)}"
    
    async def _copy_file(self, input_text: str) -> str:
        """Copy file or directory."""
        parts = input_text.split()
        if len(parts) < 3:
            return "❌ Please specify source and destination: 'copy <source> <destination>'"
        
        source = parts[-2].strip('"\'')
        dest = parts[-1].strip('"\'')
        
        try:
            src_path = Path(source)
            dst_path = Path(dest)
            
            if not src_path.exists():
                return f"❌ Source '{source}' does not exist"
            
            if src_path.is_file():
                shutil.copy2(src_path, dst_path)
                return f"✅ Copied file '{source}' to '{dest}'"
            elif src_path.is_dir():
                shutil.copytree(src_path, dst_path)
                return f"✅ Copied directory '{source}' to '{dest}'"
            else:
                return f"❌ '{source}' is neither a file nor directory"
                
        except Exception as e:
            return f"❌ Failed to copy: {str(e)}"
    
    async def _move_file(self, input_text: str) -> str:
        """Move file or directory."""
        parts = input_text.split()
        if len(parts) < 3:
            return "❌ Please specify source and destination: 'move <source> <destination>'"
        
        source = parts[-2].strip('"\'')
        dest = parts[-1].strip('"\'')
        
        try:
            src_path = Path(source)
            dst_path = Path(dest)
            
            if not src_path.exists():
                return f"❌ Source '{source}' does not exist"
            
            shutil.move(src_path, dst_path)
            return f"✅ Moved '{source}' to '{dest}'"
                
        except Exception as e:
            return f"❌ Failed to move: {str(e)}"
    
    def can_handle(self, input_text: str) -> bool:
        """Check if this agent can handle the input."""
        file_keywords = ['file', 'folder', 'directory', 'read', 'write', 'create', 'delete', 'list', 'save', 'copy', 'move', 'ls', 'dir', 'cat', 'rm', 'cp', 'mv']
        input_lower = input_text.lower()
        return any(keyword in input_lower for keyword in file_keywords)
