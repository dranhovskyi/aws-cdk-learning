#!/usr/bin/env python3
import aws_cdk as cdk
from projects_stack import ProjectsStack

app = cdk.App()
ProjectsStack(app, "ProjectsStack")
app.synth()
