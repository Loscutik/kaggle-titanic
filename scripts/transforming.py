class FeaturesMean:
    '''fill missing values by mean of treated column among given features

        fit method calculates means of the given treated_columns for all crosses of given features.  
        If treated_columns is None (default), mean is calculated for all set's columns.

        transform method returns the copy of the given set 
        where missing values in treated_columns is filled by mean corresponding the given features. 
        If there was no mean for the corresponding features, 'not_defined_filler' is used.  
        
        !Note: tested for None, 1, 2 and 3 features
    '''
    def __init__(self, not_defined_filler = 0, features = None, treated_columns = None, rounded = True):
        self.not_defined_filler = not_defined_filler
        self.rounded = rounded
        if features != None and len(features)<1:
            raise ValueError('if feature is not `None` it must be a list of at least 1 length ')
        self.features = features
        if features != None:
            self.indexes = features[1:]
            self.columns = features[0]
        self.treated_columns = treated_columns
        
    def fit(self, df, y=[], **kwargs):
        if self.treated_columns == None:
                self.treted_columns = list(df.columns)
                
        if self.features == None:
            if self.rounded:
                self.means = {tr_col: df[tr_col].mean().round() for tr_col in self.treated_columns}
            else:
                self.means = {tr_col: df[tr_col].mean() for tr_col in self.treated_columns}
        else:
            if self.columns in self.treated_columns:
                self.treated_columns.remove(self.columns)
            for col in self.indexes:
                if col in self.treated_columns:
                    self.treated_columns.remove(col)
            if self.rounded:
                self.means = {tr_col: df.pivot_table(tr_col, index=self.indexes, columns = self.columns, aggfunc = 'mean').round() 
                          for tr_col in self.treated_columns} 
            else:
                self.means = {tr_col: df.pivot_table(tr_col, index=self.indexes, columns = self.columns, aggfunc = 'mean') 
                          for tr_col in self.treated_columns} 
            
        
        
        return self
        
    
    def get_mean_for_col(self, row, col):
        '''
        returns mean from self.means  for the given column (col) in the row
        '''
        
        if self.features == None:
            return self.means[col]
        
        tbl = self.means[col]
        if row[self.columns] not in tbl.columns:
            return self.not_defined_filler
        
        # there is column in the mean table
        tbl = tbl[row[self.columns]]
        
        if len(self.indexes) == 0:
            return tbl[col] # pivot_table with an empty index will create a table with index = name of 'value' column 
            
         # walk through features used as index in the pivot table  
        for f in self.indexes: #
            if row[f] not in tbl.index.get_level_values(0): # get_level_values(0) get level 0 for the lessen tbl
                return self.not_defined_filler
            tbl = tbl[row[f]] # lessen pivot table's size
        return tbl # on the last step tbl is a number 
        
    def transform(self, df, y=[], **kwargs):
        import numpy as np
        def fillna(row):
            row = row.copy()
            for col in self.treated_columns:
                if np.isnan(row[col]):
                    mean = self.get_mean_for_col(row,col)
                    if np.isnan(mean):
                        row[col] = self.not_defined_filler
                    else:
                        row[col] = mean
            return row
            
        return df.apply(fillna, axis=1)
            
   