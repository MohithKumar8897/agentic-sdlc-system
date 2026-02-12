"""
Main entry point for the Agentic SDLC System
"""
import os
import sys
from colorama import init, Fore, Style
from src.config.settings import settings
from src.graph.workflow import SDLCWorkflow

# Initialize colorama for Windows
init(autoreset=True)

def print_banner():
    """Print application banner"""
    banner = f"""
{Fore.CYAN}{'='*80}
{Fore.CYAN}  ___                  _   _        ____  ____  _     ____ 
{Fore.CYAN} / _ \\ __ _  ___ _ __ | |_(_) ___  / ___||  _ \\| |   / ___|
{Fore.CYAN}| | | / _` |/ _ \\ '_ \\| __| |/ __| \\___ \\| | | | |  | |    
{Fore.CYAN}| |_| | (_| |  __/ | | | |_| | (__   ___) | |_| | |__| |___ 
{Fore.CYAN} \\___/ \\__, |\\___|_| |_|\\__|_|\\___| |____/|____/|_____\\____|
{Fore.CYAN}       |___/                                                 
{Fore.CYAN}
{Fore.GREEN}Agentic SDLC System - From BRD to Test Cases & Test Data
{Fore.YELLOW}Powered by LangGraph & Google Gemini
{Fore.CYAN}{'='*80}
{Style.RESET_ALL}"""
    print(banner)

def create_output_directories():
    """Create output directories if they don't exist"""
    directories = [
        settings.OUTPUT_DIR,
        settings.BRD_DIR,
        settings.TEST_CASES_DIR,
        settings.TEST_DATA_DIR
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    
    print(f"{Fore.GREEN}✓ Output directories created{Style.RESET_ALL}")

def get_sample_brd():
    """Return a sample BRD for demonstration"""
    return """
# Business Requirements Document (BRD)
## Project: Online Shopping Cart System

### 1. Overview
Develop a shopping cart feature for an e-commerce platform that allows users to add, update, and remove items before checkout.

### 2. Functional Requirements

#### 2.1 Add to Cart
- Users must be able to add products to their shopping cart
- Each product should display: name, price, image, and available quantity
- Users can specify quantity when adding items
- System should validate product availability before adding

#### 2.2 Update Cart
- Users can modify the quantity of items in their cart
- Users can remove items from their cart
- Cart should automatically recalculate totals when items are modified

#### 2.3 Cart Display
- Display all items in the cart with product details
- Show subtotal for each item (price × quantity)
- Display cart total (sum of all items)
- Show applicable taxes and shipping costs

#### 2.4 Cart Persistence
- Cart should persist across user sessions
- Cart should be saved when user logs out
- Cart should be restored when user logs back in

### 3. Non-Functional Requirements
- Response time: < 2 seconds for cart operations
- Support up to 100 items per cart
- Handle concurrent cart updates
- Ensure data consistency

### 4. Business Rules
- Maximum quantity per item: 10 units
- Minimum order value: $10
- Out-of-stock items cannot be added
- Price changes should reflect immediately in cart
"""

def main():
    """Main execution function"""
    try:
        # Print banner
        print_banner()
        
        # Validate settings
        print(f"\n{Fore.YELLOW}Validating configuration...{Style.RESET_ALL}")
        settings.validate()
        print(f"{Fore.GREEN}✓ Configuration validated{Style.RESET_ALL}")
        
        # Create output directories
        print(f"\n{Fore.YELLOW}Setting up output directories...{Style.RESET_ALL}")
        create_output_directories()
        
        # Get BRD input
        print(f"\n{Fore.YELLOW}Loading Business Requirements Document...{Style.RESET_ALL}")
        
        # Check if BRD file is provided as argument
        if len(sys.argv) > 1:
            brd_file = sys.argv[1]
            if os.path.exists(brd_file):
                with open(brd_file, 'r', encoding='utf-8') as f:
                    brd_input = f.read()
                print(f"{Fore.GREEN}✓ BRD loaded from: {brd_file}{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}✗ BRD file not found: {brd_file}{Style.RESET_ALL}")
                print(f"{Fore.YELLOW}Using sample BRD instead...{Style.RESET_ALL}")
                brd_input = get_sample_brd()
        else:
            print(f"{Fore.YELLOW}No BRD file provided. Using sample BRD...{Style.RESET_ALL}")
            brd_input = get_sample_brd()
        
        # Save BRD to output
        brd_output_path = os.path.join(settings.BRD_DIR, "input_brd.txt")
        with open(brd_output_path, 'w', encoding='utf-8') as f:
            f.write(brd_input)
        print(f"{Fore.GREEN}✓ BRD saved to: {brd_output_path}{Style.RESET_ALL}")
        
        # Initialize and run workflow
        print(f"\n{Fore.YELLOW}Initializing SDLC Workflow...{Style.RESET_ALL}")
        workflow = SDLCWorkflow()
        
        # Execute workflow
        final_state = workflow.run(brd_input)
        
        # Check for errors
        if final_state["errors"]:
            print(f"\n{Fore.RED}⚠️ Workflow completed with errors{Style.RESET_ALL}")
            return 1
        else:
            print(f"\n{Fore.GREEN}✅ Workflow completed successfully!{Style.RESET_ALL}")
            return 0
            
    except Exception as e:
        print(f"\n{Fore.RED}❌ Fatal Error: {str(e)}{Style.RESET_ALL}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
