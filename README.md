# Computer Networks Lab

**Yalamaddi Prashanth** · 25MVCSMR0538 · AI/ML CSM-D · II-II

| Experiment | Task | Run from the experiment folder |
| --- | --- | --- |
| [1](Experiment-1/) | Network hardware and connectivity | Review [the Linux command transcript](Experiment-1/Experiment1.txt) and terminal captures. |
| [2](Experiment-2/) | Domain lookup over TCP | Start `python DNS_SERVER.py`, then run `python DNS_CLIENT.py` and enter `google.com`. |
| [3](Experiment-3/) | Connectionless messaging | Start `python udp_server.py`, then run `python udp_client.py`. Enter `exit` to stop the client. |
| [4](Experiment-4/) | TCP file transfer | Start `python tcp_server.py`, then run `python tcp_client.py`. Compare `office_note.txt` and `received_note.txt`. |
| [5](Experiment-5/) | TCP echo and chat | Run the echo or chat server, then its client in a second terminal. Both pairs use loopback. |

Use Python 3.9 or later and separate terminals for each client and server. The initial runs used two processes on the same Linux host at `192.168.1.7`. For a different network, change the server address in both scripts to the address assigned to the receiving computer. Stop the DNS and UDP servers with Ctrl+C after testing.

A [second TCP transfer](Experiment-4/transfer_test.txt) used isolated network namespaces on one host, with a virtual Ethernet link from 192.168.1.8 to 192.168.1.7. The source and destination files matched byte for byte.

For a two-computer transfer, put the server script on the receiving computer and the client script and note on the sending computer. Set the server's bind address to its own LAN address, start it, and run `python tcp_client.py SERVER_IP` on the sender with that address. The TCP server accepts one file up to 1 MiB and replaces `received_note.txt` after validation. Use a trusted lab network and sample data.

The DNS and UDP programs adapt the supplied CN lab examples. The recorded command output and screenshots come from local runs. DNS results and temporary client ports may differ between runs.

## Lab reports

Each assessment has its own completed day-to-day Word document with the code, output and results.

- Experiment 1 · [PDF](Experiment-1/25MVCSMR0538_CN_Experiment_01.pdf) · [Word](Experiment-1/25MVCSMR0538_CN_Experiment_01.docx)
- Experiment 2 · [PDF](Experiment-2/25MVCSMR0538_CN_Experiment_02.pdf) · [Word](Experiment-2/25MVCSMR0538_CN_Experiment_02.docx)
- Experiment 3 · [PDF](Experiment-3/25MVCSMR0538_CN_Experiment_03.pdf) · [Word](Experiment-3/25MVCSMR0538_CN_Experiment_03.docx)
- Experiment 4 · [PDF](Experiment-4/25MVCSMR0538_CN_Experiment_04.pdf) · [Word](Experiment-4/25MVCSMR0538_CN_Experiment_04.docx)
- Experiment 5 · [PDF](Experiment-5/25MVCSMR0538_CN_Experiment_05.pdf) · [Word](Experiment-5/25MVCSMR0538_CN_Experiment_05.docx)
