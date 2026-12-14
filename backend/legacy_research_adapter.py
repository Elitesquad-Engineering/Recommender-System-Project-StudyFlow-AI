"""Read the synthetic activity log used in the original research experiment."""
import pandas as pd
from .seed import table

def student_week_events():
    records=pd.DataFrame(table('resource_interactions'))
    records['week']=pd.to_datetime(records.event_at).dt.isocalendar().week.astype(int)
    return records[['student_id','week','event_type','event_at']].rename(columns={'event_type':'activity_type'})
