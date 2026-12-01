{
  lib,
  buildPythonPackage,
  hatch,
  pydantic,
}:
buildPythonPackage {
  pname = "qhistory";
  version = "1.0.0";
  pyproject = true;

  src = ./.;

  build-system = [
    hatch
  ];

  dependencies = [
    pydantic
  ];

  pythonImportsCheck = [ "qhistory" ];

  meta = {
    description = "";
    homepage = "https://github.com/theobori/qhistory";
    license = lib.licenses.mit;
  };
}
