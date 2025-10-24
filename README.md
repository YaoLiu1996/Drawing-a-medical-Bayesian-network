# Surgical Decision-Making Bayesian Network Analysis

A Python tool for analyzing medical data using Bayesian networks, specifically designed for surgical decision support systems. This tool automatically learns causal relationships between variables and identifies the Markov blanket of target variables for feature selection.

## Features

- **Bayesian Network Learning**: Uses Hill Climbing algorithm with BIC scoring to learn network structure
- **Markov Blanket Analysis**: Identifies parent, child, and spouse nodes for target variables
- **Data Discretization**: Custom discretization function for continuous variables
- **Dual Visualization**: Generates both complete network and local Markov blanket subgraphs
- **Multi-sheet Support**: Processes multiple Excel worksheets with flexible configuration
- **Chinese Font Support**: Proper display of Chinese characters in visualizations

## Requirements

```bash
pip install bnlearn pandas numpy networkx matplotlib
```

## Quick Start

### 1. Configure Data Path

```python
data_path = 'path/to/your/data.xlsx'
```

### 2. Set Up Worksheet Configuration

```python
sheets_info = [
    {
        "sheet_name": "Your sheet name",
        "variable_name": 'Your target variable name',
        "special_columns": {
            # Example: Column 13 (index 12) uses bins [50, 75] for discretization
            # 12: {"bins": [50, 75]},
            # Example: Column 14 (index 13) uses bins [1.5, 3.0] for discretization
            # 13: {"bins": [1.5, 3.0]}
        }
    }
]
```

### 3. Run Analysis

```bash
python surgical-decision-making.py
```

## Core Functions

### `discretize_column_values(data, bins)`
Converts continuous variables to discrete values using custom bin boundaries:
- Sorts bin boundaries and adds infinity bounds
- Returns integer-coded discrete values
- Handles edge cases with proper boundary inclusion

### `get_markov_blanket_details(G, node)`
Extracts comprehensive Markov blanket information:
- **Parents**: Direct predecessor nodes
- **Children**: Direct successor nodes  
- **Spouses**: Other parents of child nodes
- **Markov Blanket**: Complete set of relevant nodes

## Output

### Console Results
```
Sheet: Sheet1, Variable: Surgical_Classification
Parent nodes: ['Age', 'Gender']
Child nodes: ['Complications', 'Recovery_Time']
Spouse nodes (other parents of children): ['Preoperative_Status']
Markov blanket nodes: ['Age', 'Gender', 'Complications', 'Recovery_Time', 'Preoperative_Status']
```

### Visualizations
1. **Complete Bayesian Network**: Shows all variables and relationships
2. **Markov Blanket Subgraph**: Focuses on target variable and its Markov blanket

## Configuration Options

### Special Columns
Configure discretization for specific columns:
```python
special_columns = {
    column_index: {
        "bins": [bin1, bin2, ...]
    }
}
```

- `column_index`: Zero-based column index
- `bins`: List of bin boundaries for discretization

## Visualization Features

- **Node Styling**: 
  - Default nodes: White background
  - Target nodes: Light blue highlight
  - Uniform size: 2000 units
  - Black borders with 1.2pt width

- **Layout**: Circular layout for clear visualization
- **Font**: SimHei font with Chinese character support
- **Size**: 8pt font, bold weight

## Error Handling

Comprehensive error handling for:
- Excel file reading failures
- Column index out of bounds
- Data processing exceptions
- Network modeling errors
- Visualization issues

## Use Cases

- **Medical Decision Support**: Identify key factors affecting surgical outcomes
- **Feature Selection**: Find most relevant variables for prediction
- **Causal Discovery**: Learn causal relationships in medical data
- **Risk Assessment**: Analyze factors contributing to patient risk

## Technical Details

- **Algorithm**: Hill Climbing (HC) with BIC scoring
- **Libraries**: bnlearn, pandas, numpy, networkx, matplotlib
- **Data Format**: Excel (.xlsx) files
- **Output**: Console results + dual network visualizations

## License

This project is designed for academic and research purposes. Please ensure compliance with data privacy regulations when working with medical data.
