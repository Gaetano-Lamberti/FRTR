% Example 4.20 - series-parallel: ODEs + Levenberg-Marquardt
t = [0 .5 1 1.5 2 3 4 6 8 10]';
D{1} = [1 .806 .663 .571 .493 .381 .287 .173 .107 .065     % 300 K
        1 .811 .711 .640 .598 .552 .530 .498 .480 .477
        0 .185 .258 .293 .292 .263 .231 .178 .140 .121]';
D{2} = [1 .679 .498 .359 .280 .170 .103 .039 .018 .009     % 330 K
        1 .711 .631 .579 .554 .515 .506 .481 .473 .487
        0 .245 .241 .218 .187 .144 .116 .073 .052 .041]';
opt = optimoptions('lsqnonlin', 'Algorithm', 'levenberg-marquardt');
for j = 1:2
    res = @(k) reshape(model(k, t) - D{j}, [], 1);
    [k, ~, ~, ~, ~, ~, J] = lsqnonlin(res, [0.5 1], [], [], opt);
    fprintf('k1 = %.3f, k2 = %.3f L/(mol min)\n', k)
end

function C = model(k, t)               % Eqs. (4.44)
f = @(~, C) [-k(1)*C(1)*C(2);
             -k(1)*C(1)*C(2) + k(2)*C(3)^2;
              k(1)*C(1)*C(2) - 2*k(2)*C(3)^2];
[~, C] = ode45(f, t, [1 1 0], odeset('RelTol', 1e-8, 'AbsTol', 1e-10));
end
