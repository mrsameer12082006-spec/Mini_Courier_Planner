# Screenshot checklist — Mini Courier Planner

Open the extracted project folder in VS Code. Run the commands using the integrated terminal. Replace python with py if needed. Use Windows + Shift + S to capture the terminal or opened image; save the screenshots into screenshots/ using the suggested names.

| No. | Phase | Command / source | What must be visible | Save as |
|---|---|---|---|---|
| 1 | 1 | python main.py --stage design | Depot, vehicle capacity, parcel table, weighted adjacency list | 01_design.png |
| 2 | 1 | README.md design diagram (Markdown preview) | Stages and flow from input to final route | 02_pipeline.png |
| 3 | 2 | python main.py --stage sort | Sorted parcel table, deadline order and parcel IDs | 03_sorting.png |
| 4 | 2 | python main.py --stage pack | DP table with final value of 220 | 04_dp_table.png |
| 5 | 2 | Same command; scroll to selected parcels | 5 parcels, maximum priority 220, weight 16/16 kg | 05_packing.png |
| 6 | 3 | python main.py --stage paths | Dijkstra distances, paths and delivery-stop matrix | 06_shortest_paths.png |
| 7 | 3 | python main.py --stage route | Delivery order, each leg, total length 39, actual road path | 07_route.png |
| 8 | 4 | python -m unittest -v | Nine passing tests and OK | 08_tests.png |
| 9 | 4 | python performance.py | Five brute-force trials and five benchmark results marked PASS | 09_benchmark.png |
| 10 | 4 | Open outputs/runtime_chart.png | Runtime vs number of parcels | 10_runtime_chart.png |
| 11 | 4 | Open outputs/comparison_chart.png | Comparison of algorithms at 400 parcels | 11_comparison_chart.png |
| 12 | 5 | python main.py | Final output with program completion; use more than one capture if needed | 12_final_demo.png |

Optional: Screenshot of the GitHub repository after you have reviewed and uploaded your own project. Use only your own actual run outputs, not the output of a classmate's project. The generated PNGs can also be inserted directly into the report as figures instead of screenshots of the images.

Keep the full console output visible, avoid cutting off headings or final values, and use the same benchmark run for the report, charts and CSV. The supplied output files demonstrate that the package was tested; rerun locally for personal screenshot evidence.
