from typing import List, Optional, Any
from dataclasses import dataclass

@dataclass
class PartitionInfo:
    row_count: int
    uncompressed_size: int

@dataclass
class RowType:
    name: str
    database: str
    schema: str
    table: str
    scale: int
    nullable: bool
    precision: int
    type: str
    byte_length: Optional[str] = None
    collation: Optional[str] = None
    length: Optional[str] = None

@dataclass
class ResultSetMetaData:
    num_rows: int
    format: str
    partition_info: List[PartitionInfo]
    row_type: List[RowType]

@dataclass
class SnowflakeResponse:
    result_set_meta_data: ResultSetMetaData
    data: List[List[str]]
    code: str
    statement_status_url: str
    request_id: str
    sql_state: str
    statement_handle: str
    message: str
    created_on: int