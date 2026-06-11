pipeline_name = "HitaVir Sales ETL"
total_records = 50000
failure_rate = 0.023
is_production = True
last_error = None

failed_records = int(total_records * failure_rate)
success_rate = (1 - failure_rate) * 100


print(f"Pipeline Name: {pipeline_name}")
print(f"Total Records: {total_records}")
print(f"Failure Rate: {failure_rate}")
print(f"Failed Records: {failed_records}")
print(f"Success Rate: {success_rate:.2f}%")
print(f"Production: {is_production}")
print(f"Last Error: {last_error}")

 
git --version

git init
