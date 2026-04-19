import boto3
import json

# Configuration
REGION = ''
INSTANCE_ID = ''

ec2 = boto3.client('ec2', region_name=REGION)

def lambda_handler(event, context):
    # 1. Extract the 'action' parameter from the Query String
    query_params = event.get('queryStringParameters', {})
    action = query_params.get('action', '').lower()
    
    try:
        if action == 'start':
            ec2.start_instances(InstanceIds=[INSTANCE_ID])
            message = f"Execution successful: Starting {INSTANCE_ID}"
        elif action == 'stop':
            ec2.stop_instances(InstanceIds=[INSTANCE_ID])
            message = f"Execution successful: Stopping {INSTANCE_ID}"
        else:
            return {
                "statusCode": 400, 
                "body": json.dumps({"error": "Missing or invalid action."})
            }

        return {
            "statusCode": 200,
            "body": json.dumps({"message": message, "instance_id": INSTANCE_ID})
        }
        
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
