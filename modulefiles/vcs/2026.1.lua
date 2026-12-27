help("Loads Mock Synopsys VCS environment and FlexLM license pointer")
whatis("Name: Synopsys VCS (Mock)")
whatis("Version: 2026.1")

setenv("EDA_SIMULATOR", "vcs")
setenv("VCS_HOME", "/opt/eda/synopsys/vcs/2026.1")
setenv("LM_LICENSE_FILE", "27000@mock-flexlm")
